"""B1 baseline command: a clean bundle passes rows 1 to 5; each planted fault fails its row."""
import json, os, shutil, subprocess
import pytest
from fixtures.synth import build
from glcv import baseline as B, checks as C

CORE = '''import hashlib
def node_key(tree, path):
    path = tuple(path)
    if not all(type(o) is int and o >= 1 for o in path):
        raise ValueError("bad_ord")
    return "n:" + hashlib.sha256(("node|" + tree + "|" + ",".join(map(str, path))).encode()).hexdigest()
'''
PIN = "6675c9d3df66487db15295d4ee920ee578570330"


@pytest.fixture(scope="module")
def world(tmp_path_factory):
    root = str(tmp_path_factory.mktemp("b1"))
    d = os.path.join(root, "repo", "compiler", "ids")
    os.makedirs(d)
    open(os.path.join(d, "__init__.py"), "w").close()
    with open(os.path.join(d, "keys.py"), "w") as f:
        f.write(CORE)
    g = ["git", "-C", os.path.join(root, "repo"), "-c", "user.name=t", "-c", "user.email=t@t.invalid"]
    for a in (["init", "-q"], ["add", "."], ["commit", "-q", "-m", "core"]):
        subprocess.run(g + a, check=True, capture_output=True)
    pin = subprocess.run(g + ["rev-parse", "HEAD"], check=True, capture_output=True, text=True).stdout.strip()
    return root, os.path.join(root, "repo", ".git"), pin


def kids(w):
    ix = C.Index(w["b"])
    r = ix.by_key[ix.trees[w["smap"][0]["tree_id"]]["root_key"]]
    ch = sorted(ix.children[r["node_key"]], key=lambda c: C.segs(c)[0][1])
    assert len(ch) >= 2
    return ix, r, ch


def leaf(w):
    ix = C.Index(w["b"])
    return next(n for n in ix.tree_nodes[w["smap"][0]["tree_id"]] if not ix.children.get(n["node_key"]))


def gap(w, mark=False):
    ix, r, ch = kids(w)
    gone, st = set(), [ch[0]]
    while st:
        x = st.pop(); gone.add(x["node_key"]); st += ix.children.get(x["node_key"], [])
    w["b"].tables["node"] = [x for x in w["b"].rows("node") if x["node_key"] not in gone]
    txt = r["segments"][0][0]
    r["segments"] = [[txt, 0, 1, "lead_in"]]
    if mark:
        w["b"].tables.setdefault("notread", []).append({"document": w["smap"][0]["source_sha256"], "reason": "unparsed",
                                                         "span": [txt, 0, len(w["b"].blobs[txt])]})


def overlap(w):
    _, _, ch = kids(w)
    ch[0]["segments"][0][2] = C.segs(ch[1])[0][1] + 1


def run(world, name, edit=None, edit2=None, rerun=True, monkeypatch=None):
    root, repo, pin = world
    core = B.load_core(repo, pin)
    b = build()
    ix = C.Index(b)
    new = {n["node_key"]: core.node_key(n["tree_id"], ix.ord_path(n)[1:]) for n in b.rows("node")}
    for n in b.rows("node"):
        n["node_key"], n["parent_key"] = new[n["node_key"]], new.get(n["parent_key"])
    for t in b.rows("tree"):
        t["root_key"] = new.get(t["root_key"])
    b.manifest["commit"] = pin
    ix, base = C.Index(b), os.path.join(root, name, "b1")
    os.makedirs(os.path.join(base, "held"))
    text = {t["text_sha256"]: t for t in b.rows("text")}
    stated = {r["tree_id"]: r["count"] for r in b.rows("stated_count") if r["kind"] == "provision"}
    smap = []
    for t in b.rows("tree"):
        sg = C.segs(ix.by_key[t["root_key"]]) if t["root_key"] in ix.by_key else []
        if len(sg) != 1 or text[sg[0][0]]["method"] != "as_received" or sg[0][1:3] != (0, len(b.blobs[sg[0][0]])):
            continue
        src = text[sg[0][0]]["source_sha256"]
        p = os.path.join(base, "held", "%d.bin" % len(smap))
        with open(p, "wb") as f:
            f.write(b.blobs[src])
        smap.append(dict(id="unit:%d" % len(smap), tree_id=t["tree_id"], source_sha256=src, path=p,
                         shard="sample/s00", stated_provisions=stated.get(t["tree_id"])))
    ids = [r["id"] for r in smap]
    man = dict(branch="glc-f-example", commit=pin, harness=pin, identity=pin, eligible=ids, seed=7, sample=list(ids),
               store=["sample/s00"], source_map="sources.jsonl")
    w = dict(b=b, man=man, smap=smap)
    if edit:
        edit(w)
    b.save(os.path.join(base, "sample/s00"))
    if edit2:
        edit2(w)
    b.save(os.path.join(root, name, "rerun", "sample/s00"))
    with open(os.path.join(base, "sources.jsonl"), "w") as f:
        f.write("".join(json.dumps(r) + "\n" for r in w["smap"]))
    with open(os.path.join(base, "bundle.json"), "w") as f:
        json.dump(man, f)
    if monkeypatch:
        monkeypatch.setattr(B, "planted_row", lambda: B.row("planted", 1, 1, 1.0, "stub"))
    res = B.run(os.path.join(base, "bundle.json"), os.path.join(root, name, "rerun") if rerun else None, repo)
    return {r["check"]: r for r in res["rows"]}, res


def test_clean_bundle_passes_every_row(world):
    rows, res = run(world, "clean")
    assert {k: r["status"] for k, r in rows.items()} == dict.fromkeys(
        ("bundle", "exact_source", "nothing_lost", "counts", "keys", "planted"), "pass"), rows
    assert rows["exact_source"]["den"] >= 5 and rows["counts"]["den"] >= 1 and rows["planted"]["den"] >= 50
    assert res["rows_1_to_6"] == "pass"
    # B1.7 lists min(100, nodes of the sampled trees); counted here from the files the command read.
    base = os.path.join(world[0], "clean", "b1")
    with open(os.path.join(base, "sources.jsonl")) as f:
        trees = {json.loads(l)["tree_id"] for l in f}
    nodes = [n["node_key"] for n in B.Bundle.load(os.path.join(base, "sample/s00")).rows("node") if n["tree_id"] in trees]
    assert 0 < len(nodes) < 100 and sorted(x["node_key"] for x in res["spot"]) == sorted(nodes)


FAULTS = {
    "source_byte": (lambda w: w["b"].blobs.__setitem__(w["smap"][0]["source_sha256"], b"x"), "exact_source"),
    "held_file": (lambda w: open(w["smap"][0]["path"], "wb").write(b"other"), "exact_source"),
    "root_starts_late": (lambda w: kids(w)[1]["segments"][0].__setitem__(1, 1), "exact_source"),
    "text_in_no_node": (gap, "nothing_lost"),
    "text_in_two_nodes": (overlap, "nothing_lost"),
    "count_off_by_one": (lambda w: next(r for r in w["smap"] if r["stated_provisions"] is not None)
                         .__setitem__("stated_provisions", 99), "counts"),
    "no_count_stated": (lambda w: [r.__setitem__("stated_provisions", None) for r in w["smap"]], "counts"),
    "key_not_from_contract": (lambda w: leaf(w).__setitem__("node_key", "n:" + "0" * 64), "keys"),
    "sample_not_the_draw": (lambda w: w["man"]["sample"].pop(), "bundle"),
    "store_other_commit": (lambda w: w["b"].manifest.__setitem__("commit", "0" * 40), "bundle"),
    "pin_not_in_repository": (lambda w: w["man"].__setitem__("identity", "f" * 40), "keys"),
}


@pytest.mark.parametrize("name", sorted(FAULTS))
def test_planted_fault_fails_its_row(world, monkeypatch, name):
    edit, check = FAULTS[name]
    rows, res = run(world, name, edit, monkeypatch=monkeypatch)
    assert rows[check]["status"] == "fail" and res["rows_1_to_6"] == "fail", rows[check]


def test_rerun_with_other_keys_or_no_rerun_fails_keys(world, monkeypatch):
    rows, _ = run(world, "rerun_differs", None, lambda w: leaf(w).__setitem__("node_key", "n:" + "1" * 64),
                  monkeypatch=monkeypatch)
    assert rows["keys"]["status"] == "fail"
    rows, _ = run(world, "no_rerun", rerun=False, monkeypatch=monkeypatch)
    assert rows["keys"]["status"] == "fail" and rows["exact_source"]["status"] == "pass"


def test_marked_unparsed_text_is_not_lost(world, monkeypatch):
    rows, _ = run(world, "gap_marked", lambda w: gap(w, True), monkeypatch=monkeypatch)
    assert rows["nothing_lost"]["threshold"] == 1.0
    assert rows["nothing_lost"]["status"] == "pass", rows["nothing_lost"]


@pytest.mark.skipif(not os.path.isdir(B.REPO), reason="repository not on this machine")
def test_identity_core_loads_at_its_pin():
    core = B.load_core(B.REPO, PIN)
    t = "t:" + "0" * 64
    assert core.node_key(t, []).startswith("n:") and core.node_key(t, []) != core.node_key(t, [1])


@pytest.mark.parametrize("fault", ["foreign", "missing", "both_child", "both_foreign"])
def test_root_binding(world, monkeypatch, fault):
    """FLAG-10204: identical node pools do not imply identical, valid roots."""
    def change(w):
        ix, root, children = kids(w)
        t = ix.trees[root["tree_id"]]
        if fault == "missing":
            del t["root_key"]
        elif fault == "both_child":
            t["root_key"] = children[0]["node_key"]
        else:
            t["root_key"] = ix.trees[w["smap"][1]["tree_id"]]["root_key"]

    both = fault.startswith("both_")
    rows, _ = run(world, fault, change if both else None, None if both else change,
                  monkeypatch=monkeypatch)
    assert rows["keys"]["status"] == "fail", rows["keys"]


@pytest.mark.parametrize("table", ["tree", "node"])
@pytest.mark.parametrize("both", [False, True])
def test_unique_root_binding(world, monkeypatch, table, both):
    """Duplicate pointers or duplicate root rows must not be hidden by indexes."""
    def duplicate(w):
        ix, root, children = kids(w)
        row = ix.trees[root["tree_id"]] if table == "tree" else root
        extra = dict(row)
        if table == "tree":
            extra["root_key"] = children[0]["node_key"]
        w["b"].rows(table).insert(0, extra)

    rows, _ = run(world, f"duplicate_{table}_{both}", duplicate if both else None,
                  None if both else duplicate, monkeypatch=monkeypatch)
    assert rows["keys"]["status"] == "fail", rows["keys"]


@pytest.mark.parametrize("side", ["primary", "rerun"])
@pytest.mark.parametrize("position", ["first", "last"])
def test_sampled_leaf_unique_across_trees(world, monkeypatch, side, position):
    """FLAG-10222: even a foreign tree outside the draw can shadow a leaf."""
    def shadow(w):
        nodes = w["b"].rows("node")
        extra = dict(leaf(w), tree_id="t:" + "0" * 64)
        nodes.insert(0 if position == "first" else len(nodes), extra)

    def restore(w):
        w["b"].rows("node").pop(0 if position == "first" else -1)

    first = side == "primary"
    rows, _ = run(world, f"shadow_{side}_{position}", shadow if first else None,
                  restore if first else shadow, monkeypatch=monkeypatch)
    assert rows["keys"]["status"] == "fail", rows["keys"]


def test_all_loss_ids_reported():
    faults = [[i, "text in two nodes"] for i in range(201)]
    result = B.row("nothing_lost", 1799, 2000, 1.0, "coverage", faults)
    assert result["exceptions"] == faults


@pytest.mark.parametrize("bad, expected", [(0, "pass"), (1, "fail"), (2, "fail")])
def test_loss_unit_is_tree(world, monkeypatch, bad, expected):
    # One sampled source fans out to 200 distinct trees. Stub the loss
    # predicate: other rows (e.g. exact source) are not being scored here.
    def expand(w):
        row = w["smap"][0]
        w["man"]["sample"] = w["man"]["eligible"] = [row["id"]]
        w["smap"][:] = [dict(row, tree_id=i) for i in range(200)]

    def tree(self, r):
        return None, {}, {}

    monkeypatch.setattr(B.Sample, "tree", tree)
    monkeypatch.setattr(B, "_lost", lambda ix, t, root, r:
                        ["gap"] * 4 + ["overlap"] if r["tree_id"] < bad else [])
    monkeypatch.setattr(B, "_exact", lambda *args: [])
    monkeypatch.setattr(B, "_count", lambda *args: [])
    monkeypatch.setattr(B, "_keys", lambda *args: lambda *args: [])
    monkeypatch.setattr(B, "spot", lambda *args: [])
    rows, _ = run(world, f"fanout_{bad}", expand, monkeypatch=monkeypatch)
    loss = rows["nothing_lost"]
    assert (loss["value"], loss["den"], loss["status"]) == (200 - bad, 200, expected), loss
    assert loss["exceptions_total"] == bad
    for i, details in enumerate(loss["exceptions"]):
        assert details[:2] == ["unit:0", i]
        assert "overlap" in details


def _fan(groups, trees=2000):
    sm = object.__new__(B.Sample)
    sm.items = [(i, []) for i in range(groups)]
    for j in range(trees):
        sm.items[max(0, j - (trees - groups))][1].append({"tree_id": str(j)})
    sm.tree = lambda r: (None, None, "root")
    return sm


@pytest.mark.parametrize("groups,bad,expected", [
    (10, 0, "pass"), (10, 1, "fail"), (10, 10, "fail"),
    (1980, 11, "fail"), (10, 201, "fail"), (2000, 10, "fail"), (2000, 11, "fail"),
])
def test_tree_loss_boundary(monkeypatch, groups, bad, expected):
    # 2,000 trees; the faults sit in the first trees, which one multi-tree input holds when groups < 2000.
    monkeypatch.setattr(B, "_lost", lambda ix, t, root, r: ["gap"] * 4 if int(r["tree_id"]) < bad else [])
    result = B.loss_row(_fan(groups))
    assert result["status"] == expected
    assert (result["value"], result["den"], result["unit"]) == (2000 - bad, 2000, "tree")
    assert result["exceptions_total"] == len(result["exceptions"]) == bad
    if bad:
        assert result["exceptions"][0] == [0, "0", "gap", "gap", "gap", "gap"]


def test_single_overlap_fails_loss_row(monkeypatch):
    monkeypatch.setattr(B, "_lost", lambda ix, t, root, r:
                        ["text in two nodes: a b"] if r["tree_id"] == "1999" else [])
    result = B.loss_row(_fan(2000))
    assert (result["status"], result["value"], result["den"]) == ("fail", 1999, 2000)
    assert result["trees_by_loss_class"] == {"overlap": 1}


def test_no_bound_tree_fails_loss_row():
    sm = object.__new__(B.Sample)
    sm.items = [("orphan", [])]
    result = B.loss_row(sm)
    assert (result["value"], result["den"], result["status"]) == (0, 1, "fail")
    assert result["trees_by_loss_class"] == {"unbound": 1}


def test_repeated_tree_does_not_dilute_loss(monkeypatch):
    # One lossy tree and one clean tree; the map names the clean tree 199 more times. Counted per
    # row this would read 200/201; per distinct tree it is 1 of 2.
    sm = object.__new__(B.Sample)
    sm.items = [("a", [{"shard": "s", "tree_id": "bad"}] + [{"shard": "s", "tree_id": "ok"}] * 200)]
    sm.tree = lambda r: (None, None, "root")
    monkeypatch.setattr(B, "_lost", lambda ix, t, root, r: ["text in no node and not marked unparsed: x"]
                        if r["tree_id"] == "bad" else [])
    result = B.loss_row(sm)
    assert (result["value"], result["den"], result["status"]) == (1, 2, "fail"), result
    assert result["repeated_bindings_total"] == 199 and result["repeated_bindings"][0] == ["a", "ok"]
    assert result["trees_by_loss_class"] == {"gap": 1}


def test_same_tree_id_in_two_shards_is_two_trees(monkeypatch):
    sm = object.__new__(B.Sample)
    sm.items = [("a", [{"shard": "s0", "tree_id": "t"}]), ("b", [{"shard": "s1", "tree_id": "t"}])]
    sm.tree = lambda r: (None, None, "root")
    monkeypatch.setattr(B, "_lost", lambda ix, t, root, r: [])
    result = B.loss_row(sm)
    assert (result["value"], result["den"], result["repeated_bindings_total"]) == (2, 2, 0)


@pytest.mark.parametrize("tid", [None, [], {}, True, 1.5])
def test_unnamed_tree_is_a_bad_unit(monkeypatch, tid):
    sm = object.__new__(B.Sample)
    sm.items = [("a", [{"shard": "s", "tree_id": tid}] * 3), ("b", [{"shard": "s", "tree_id": "ok"}])]
    sm.tree = lambda r: (None, None, "root")
    monkeypatch.setattr(B, "_lost", lambda ix, t, root, r: [])
    result = B.loss_row(sm)
    assert (result["value"], result["den"], result["status"]) == (1, 4, "fail"), result
    assert result["trees_by_loss_class"] == {"unbound": 3}


def test_loss_classes_are_counted_per_tree(monkeypatch):
    faults = {"0": ["text in no node and not marked unparsed: g"] * 3,
              "1": ["text in two nodes: a b"],
              "2": ["text in no node and not marked unparsed: g", "text in two nodes: a b"]}
    monkeypatch.setattr(B, "_lost", lambda ix, t, root, r: faults.get(r["tree_id"], []))
    result = B.loss_row(_fan(5, 1000))
    assert (result["value"], result["den"], result["status"]) == (997, 1000, "fail")
    assert result["trees_by_loss_class"] == {"gap": 2, "overlap": 2}
    assert [e[1] for e in result["exceptions"]] == ["0", "1", "2"] and len(result["exceptions"][0]) == 5
