"""B1c2: canonical identity keys (compiler/ids 97e42aa, resolver/1) persisted in the bundle rows (synthetic)."""
import pytest
from pathlib import Path

from jp_git import b1 as B
from jp_git import run_bundle as R
from test_b1 import LAWS, LAW, SUPPL

# Real corpus layout: caption line, then the label at the start of the body line (no "#").
ART = "（目的）\n\n第一条　この法律は、公布の日から施行する。\n\n２　前項の規定は、適用しない。\n".encode()
GONE = "第三条から第五条まで　削除\n".encode()
ART6 = "（定義）\n\n第六条　この法律において「試験」とは、別に定めるものをいう。\n".encode()
README = ("# 試験法\n\n[e-Gov](https://laws.e-gov.go.jp/law/411AC0000000001)\n\n| 規定 | ファイル |\n"
          "|---|---|\n| 第一条 | [art-001.md](art-001.md) |\n| 第二条 | [art-002.md](art-002.md) |\n"
          "| 第三条から第五条まで | [art-003-to-005.md](art-003-to-005.md) |\n"
          "| 第六条 | [art-006.md](art-006.md) |\n"
          "| 附則 | [suppl/original.md](suppl/original.md) |\n")
FILES = [(LAW + "/art-001.md", ART), (LAW + "/art-002.md", ART),   # equal bytes, two members
         (LAW + "/art-003-to-005.md", GONE), (LAW + "/art-006.md", ART6),
         (LAW + "/suppl/original.md", SUPPL)]

KS = "identity/1@97e42aad3cd9de74dd704ed90738f0651e7b2425"


@pytest.fixture(scope="module")
def canon():
    ids = B._ids()
    golds = {LAW: R.readme_text(README)[1]}
    reg = ids.registry.Registry()
    b, stats = B.build(FILES, golds, LAWS, ids=ids, registry=reg)
    return ids, b, stats, golds, reg


def _paths(b):
    rows = {n["node_key"]: n for n in b.rows("node")}
    out = {}
    for nk, n in rows.items():
        steps, cur = [], n
        while cur["parent_key"] is not None:
            steps.append(cur["ord"]); cur = rows[cur["parent_key"]]
        out[nk] = list(reversed(steps))
    return rows, out


def test_key_spec(canon):
    assert canon[1].manifest["key_spec"] == KS


def test_node_keys_recompute_from_parent_walk(canon):
    ids, b, *_ = canon
    K = ids.keys
    rows, paths = _paths(b)
    assert rows and all(K.node_key(n["tree_id"], paths[k]) == k for k, n in rows.items())
    for t in b.rows("tree"):
        assert t["root_key"] == K.node_key(t["tree_id"], [])


def test_tree_rendition_acquisition_recompute(canon):
    ids, b, *_ = canon
    K = ids.keys
    rend = {r["rendition_id"]: r for r in b.rows("rendition")}
    for t in b.rows("tree"):
        d = t["build_spec"]["digests"]
        spec = {k: d[k] for k in ("schema", "adapter", "rules", "labels")}
        assert t["tree_id"] == K.tree_key(t["work"], t["build_spec"]["expression"], t["rendition"], spec)
        r = rend[t["rendition"]]
        assert (r["work"], r["expression"]) == (t["work"], t["build_spec"]["expression"])
        assert r["rendition_id"] == K.rendition_key(r["expression"], r["format"], [tuple(c) for c in r["components"]])
        assert r["components"] == [[r["text"], "jp_git@1"]] and r["format"] == "marked_text"
    for a in b.rows("acquisition"):
        assert a["acquisition_id"] == K.acquisition_key(a["source_sha256"], a["holding"], a["path"], "commit", a["commit"])
    assert len({r["rendition_id"] for r in b.rows("rendition")}) == len(b.rows("rendition"))


def test_content_and_subtree_recompute(canon):
    ids, b, *_ = canon
    K = ids.keys
    from glcv import checks
    ix = checks.Index(b)
    for x in ix.nodes:
        assert x["content_key"] == K.content_key(ix.own_words(x))
        kids = ix.children.get(x["node_key"], [])
        unread = x.get("quality") in ("unread", "span_only") or x["kind"] in ("formula", "figure", "unparsed")
        assert x["subtree_key"] == K.subtree_key(x["content_key"], x["kind"],
                                                 [(c["kind"], c["subtree_key"]) for c in kids], not_read=unread)


def test_provision_pairs_minted(canon):
    ids, b, *_ = canon
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    assert provs
    minted = provs
    for n in provs:
        assert n["expression_key"][:2] == "e:"
        assert n["ext"]["provision_candidate"].startswith("jp:")
    for n in minted:
        assert ids.canon.is_minted(n["provision_key"], "provision")
    import json
    dump = json.dumps(b.tables, ensure_ascii=False)
    assert "p:jp-" not in dump and "acq:" not in dump and '"r:' not in dump
    assert len({n["provision_key"] for n in minted}) == len(minted)


def test_twins_each_get_a_distinct_provision_key(canon):
    _, b, *_ = canon
    tid = {r["build_spec"]["digests"]["file"]: r["tree_id"] for r in b.rows("tree")}
    pk = {n["tree_id"]: n["provision_key"] for n in b.rows("node") if n["kind"] == "provision"}
    a, c = pk[tid[LAW + "/art-001.md"]], pk[tid[LAW + "/art-002.md"]]
    assert a and c and a != c


def test_crosswalk_rows_one_per_provision(canon):
    ids, b, _, _, reg = canon
    provs = {n["node_key"]: n for n in b.rows("node") if n["kind"] == "provision"}
    rows = b.crosswalk.occurrences
    assert len(rows) == len(provs)
    for r in rows:
        n = provs[r["new_occurrence"]]
        assert (r["outcome"], r["basis"]) == ("new", "first_seen")
        assert r["provision_key"] == n["provision_key"] and r["pexpr"] == n["expression_key"]
        assert r["address"] == n["ext"]["provision_candidate"]
        assert reg.kind_of(r["provision_key"]) == "provision"
    again = ids.crosswalk.Crosswalk.from_blobs(ids.registry.from_blob(reg.snapshot()), b"", b.crosswalk.snapshot())
    assert again.snapshot() == b.crosswalk.snapshot()


def test_twins_distinct_trees_and_nodes(canon):
    _, b, *_ = canon
    t = {r["build_spec"]["digests"]["file"]: r["tree_id"] for r in b.rows("tree")}
    assert len(set(t.values())) == len(t) == 5
    assert t[LAW + "/art-001.md"] != t[LAW + "/art-002.md"]
    assert len({n["node_key"] for n in b.rows("node")}) == len(b.rows("node"))


def test_registry_order_free_rerun(canon):
    ids, b, _, golds, reg = canon
    b2, _ = B.build(list(reversed(FILES)), golds, LAWS, ids=ids, registry=ids.registry.Registry())
    assert b2.digest() == b.digest()
    assert b2.crosswalk.snapshot() == b.crosswalk.snapshot()
    assert len(reg.rows) == len({r["work"] for r in b.rows("rendition")}) + \
        len({r["expression"] for r in b.rows("rendition")}) + \
        sum(1 for n in b.rows("node") if n.get("provision_key"))


def test_glcv_checks_pass(canon):
    _, b, *_ = canon
    from glcv.checks import run_all
    res = run_all(b)
    res = res[0] if isinstance(res, tuple) else res
    bad = {r["check"]: r["examples"][:2] for r in res if not r["ok"]}
    assert bad == {}


def test_expression_key_changes_with_final_point():
    ids = B._ids()
    golds = {LAW: R.readme_text(README)[1]}
    f1 = [(LAW + "/art-001.md", FILES[0][1])]
    f2 = [(LAW + "/art-001.md", FILES[0][1].replace("適用しない".encode(), "適用する".encode()))]
    e = lambda fs: [n["expression_key"] for n in B.build(fs, golds, LAWS, ids=ids, registry=ids.registry.Registry())[0].rows("node")
                    if n["kind"] == "provision"]
    assert e(f1) != e(f2)


def test_persisted_recompute_all_kinds(canon):
    ids, b, *_ = canon
    pr = B.persisted_recompute(ids, b)
    assert set(pr) == {"n", "t", "m", "q", "c", "b"}
    assert all(k == d and d > 0 for k, d in pr.values())
    assert pr["n"][1] == len(b.rows("node")) and pr["t"][1] == len(b.rows("tree"))


def test_persisted_recompute_detects_a_changed_key(canon):
    import copy
    ids, b, *_ = canon
    b2 = copy.deepcopy(b)
    leaf = [n for n in b2.rows("node") if n["parent_key"] is not None][0]
    leaf["ord"] += 1                       # a moved node: its stored n no longer matches its walk
    b2.rows("tree")[0]["build_spec"]["digests"]["labels"] = "0" * 64
    pr = B.persisted_recompute(ids, b2)
    assert pr["n"][0] == pr["n"][1] - 1 and pr["t"][0] == pr["t"][1] - 1


def test_b1check_on_saved_bundle(canon, tmp_path):
    import os
    from jp_git import b1check
    ids, b, _, _, reg = canon
    b.save(str(tmp_path / "trees"))
    (tmp_path / "registry.jsonl").write_bytes(reg.snapshot())
    (tmp_path / "crosswalk.jsonl").write_bytes(b.crosswalk.snapshot())
    harness = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    assert b1check.main(str(tmp_path / "trees"), harness, str(tmp_path / "registry.jsonl"),
                        str(tmp_path / "crosswalk.jsonl")) == 0


def _pexpr(files):
    ids = B._ids()
    golds = {LAW: R.readme_text(README)[1]}
    b = B.build(files, golds, LAWS, ids=ids, registry=ids.registry.Registry())[0]
    return [n["expression_key"] for n in b.rows("node") if n["kind"] == "provision"], ids


COUNTED = "自動車道標識の様式は、別表の通りとする。\n\n２　前項の様式は、告示する。\n".encode()


def test_unlabelled_whole_file_provision_keeps_first_line():
    """FLAG-10216: a provision with no printed label: its first line is operative text."""
    f = [(LAW + "/main.md", COUNTED)]
    golds = {LAW: R.readme_text(README)[1]}
    ids = B._ids()
    b = B.build(f, golds, LAWS, ids=ids, registry=ids.registry.Registry())[0]
    provs = [n for n in b.rows("node") if n["kind"] == "provision"]
    if not provs:
        pytest.skip("main.md emits no provision row in this layout")
    K = ids.keys
    unl = [n for n in provs if not (n.get("label_source") == "text" and n.get("label_raw"))]
    assert unl
    e1 = [n["expression_key"] for n in unl]
    assert K.pexpr_key(COUNTED.decode()) in e1
    e2, _ = _pexpr([(LAW + "/main.md", COUNTED.replace("別表".encode(), "付表".encode()))])
    assert set(e1) - set(e2)


def test_unlabelled_lead_strips_heading_and_caption_only():
    from jp_git import ids_bind as I
    data = "# 見出し\n\n（目的）\n第一項の文。\n".encode()
    sp = I._enacted_spans(data, "t", ["t", 0, len(data)], None, I.Bound())
    assert data[sp[0][1]:sp[0][2]].decode() == "第一項の文。\n"
    data2 = "（目的）は定める。\n".encode()
    sp2 = I._enacted_spans(data2, "t", ["t", 0, len(data2)], None, I.Bound())
    assert sp2[0][1] == 0


def test_label_not_located_keeps_whole_extent():
    from jp_git import ids_bind as I
    data = "第一条の二　本文。\n".encode()
    t = I.Bound()
    sp = I._enacted_spans(data, "t", ["t", 0, len(data)], "第九条", t)
    assert sp == [("t", 0, len(data))] and t.counts["label_not_located"] == 1


NESTED = ("（目的）\n\n第一条　次に掲げる者は、届け出なければならない。\n\n一　甲\n\n二　乙\n\n"
          "２　前項の届出は、書面でする。\n\n一　丙\n").encode()


def test_expression_key_covers_last_paragraph_and_nested_point():
    """FLAG-70161: e: covers every descendant (last paragraph, its points)."""
    base, _ = _pexpr([(LAW + "/art-001.md", NESTED)])
    for old, new in (("書面でする", "電子でする"), ("一　丙", "一　丁"), ("二　乙", "二　戊")):
        e, _ = _pexpr([(LAW + "/art-001.md", NESTED.replace(old.encode(), new.encode()))])
        assert e != base, old


def test_hull_includes_descendants_outside_own_segments():
    from jp_git import ids_bind as I
    n = {"node_key": "a", "segments": [["t", 10, 20, "lead_in"], ["t", 30, 32, "between"]]}
    kids = {"a": [{"node_key": "b", "segments": [["t", 32, 50, None]]}],
            "b": [{"node_key": "c", "segments": [["t", 50, 80, None]]}, {"node_key": "d", "segments": [["u", 0, 9, None]]}]}
    assert I._hull(n, kids) == ["t", 10, 80]


def test_pinned_core_loads_from_git():
    import subprocess
    pin = B.IDS["glc-core-id"]
    if subprocess.run(["git", "-C", str(Path(B.__file__).resolve().parents[3]), "cat-file", "-e", pin + "^{commit}"],
                      capture_output=True).returncode:
        pytest.skip("pinned commit not in this clone (history-free copy)")
    ids = B._ids(B.IDS["glc-core-id"])
    assert ids.__name__ == "glc_ids_" + B.IDS["glc-core-id"][:12]
    assert ids.SOURCE["ids_source"].startswith("git archive 97e42aa")
    assert ids.resolver.RESOLVER_VERSION == "resolver/1"
