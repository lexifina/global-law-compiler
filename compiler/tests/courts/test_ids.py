"""Core identity keys (compiler.ids.keys at ident.CORE_PIN) in court trees: root at the empty path,
children at [ord, ...]; tree key from the four build-spec digests; minted work and expression keys;
a rerun from the same registry gives the same keys; a row without a revision gives no tree."""
import hashlib, json
from compiler.ids import keys as K
from compiler.ids.canon import is_minted
from compiler.frontends.courts import adapter, ident, run
from compiler.tests.courts.test_adapter import PT, corpus, built
from glcv.checks import Index

h = lambda s: hashlib.sha256(s.encode()).hexdigest()


def test_verify4_vector():
    t = "t:5b46f3e8c4ee1d7cbdf3cf999a23bf1214c77d635f463642464d9f2f3727ca88"
    assert K.node_key(t, []) == "n:c1fef704f3f5332c1748db22ceefce207d6c429c82e1bcd00f4a5fc9406ce333"
    assert K.node_key(t, [1]) == "n:a3e008ee25c763c08356d8a0136d59654f6ce888f3bc6b4e01f6e6a00441da2d"


def test_tlacc_vector():
    r = K.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    t = K.tree_key("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert K.node_key(t, []) == "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"


def two_docs(tmp_path):
    return corpus(tmp_path, "pt-stj", [("d1", "2020-03-05", "123/19.0T8LSB.L1.S1", PT),
                                       ("d2", "2021-04-06", "9/20.1T8PRT.P1.S1", PT.replace("FULANO", "BELTRANO"))], ".md")


def recompute(b):
    ix = Index(b)
    assert b.manifest["key_spec"] == ident.KEY_SPEC
    rend = {r["rendition_id"]: r for r in b.rows("rendition")}
    for t in b.rows("tree"):
        r = rend[t["rendition"]]
        assert is_minted(t["work"], "work") and is_minted(r["expression"], "expression")
        bs = {k: v for k, v in t["build_spec"].items() if k != "expression"}
        assert K.rendition_key(r["expression"], r["format"], [tuple(c) for c in r["components"]]) == t["rendition"]
        assert K.tree_key(t["work"], t["build_spec"]["expression"], t["rendition"], bs) == t["tree_id"]
        assert t["root_key"] == K.node_key(t["tree_id"], [])
    for n in ix.nodes:
        assert "provision_key" not in n
        assert n["node_key"] == K.node_key(n["tree_id"], ix.ord_path(n)[1:])
        assert n["content_key"] == K.content_key(ix.own_words(n))
        kids = [(c["kind"], c["subtree_key"]) for c in ix.children.get(n["node_key"], [])]
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        assert n["subtree_key"] == K.subtree_key(n["content_key"], n["kind"], kids, not_read=unread)
    for a in b.rows("acquisition"):
        rk = a["revision_kind"]
        assert a["acquisition_id"] == K.acquisition_key(a["source_sha256"], a["holding"], a["path"], rk, a[rk])


def test_keys_recompute(tmp_path, monkeypatch):
    rows = two_docs(tmp_path)
    b, stats, held, res = built(tmp_path, monkeypatch, "pt-stj", rows)
    assert held["emitted"] == 2
    recompute(b)


def snap(b):
    return sorted(json.dumps(r, sort_keys=True, ensure_ascii=False)
                  for tn in ("tree", "node", "rendition", "acquisition", "decision") for r in b.rows(tn))


def test_rerun_same_registry_same_keys(tmp_path, monkeypatch):
    rows = two_docs(tmp_path)
    monkeypatch.setattr(adapter.inventory, "ROOT", str(tmp_path))
    reg = str(tmp_path / "reg.jsonl")
    one = run.build("pt-stj", rows, "run-a", ident.Minter(reg))[0]
    two = run.build("pt-stj", rows, "run-a", ident.Minter(reg))[0]   # restart: bindings read back
    assert snap(one) == snap(two)
    assert len({t["work"] for t in one.rows("tree")}) == 2


def test_no_revision_no_tree(tmp_path, monkeypatch):
    rows = two_docs(tmp_path)[:1]
    rows[0].pop("fetched_at", None)
    rows[0]["source"] = "official HTML, no retrieval time recorded"
    b, stats, held, res = built(tmp_path, monkeypatch, "pt-stj", rows)
    assert not b.rows("tree") and held["no_revision"] == 1 and stats[0]["error"].startswith("no revision")


def test_no_revision_row_is_listed_in_the_manifest(tmp_path, monkeypatch):
    """B1.3: a row left without a tree is listed with its reason and source record, never dropped silently."""
    rows = two_docs(tmp_path)[:1]
    rows[0].pop("fetched_at", None)
    rows[0]["source"] = "official HTML, no retrieval time recorded"
    b, stats, held, res = built(tmp_path, monkeypatch, "pt-stj", rows)
    ne = b.manifest["not_emitted"]
    assert ne["rows"] == 1 and ne["by_reason"] == {"no revision": 1}
    d = ne["list"][0]
    assert d["id"] == stats[0]["id"] and d["reason"].startswith("no revision")
    assert d["source_record"] == "official HTML, no retrieval time recorded"
    assert d["corpus_root_retrieval"] is None and d["corpus_root_basis"] == "no corpus.json crawl instant"


def test_emitted_rows_are_not_listed(tmp_path, monkeypatch):
    rows = two_docs(tmp_path)
    b, stats, held, res = built(tmp_path, monkeypatch, "pt-stj", rows)
    assert held["emitted"] == 2 and b.manifest["not_emitted"] == dict(rows=0, by_reason={}, list=[])
