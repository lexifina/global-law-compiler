"""Keys come from the identity core (compiler.ids, identity/1, pinned in landprov/ident.py): tree_key over
(work, expression, rendition, the four build-spec digests); node_key(tree, []) for the root and
node_key(tree, [ord, ...]) below it; rendition_key over the ordered (text hash, recipe) components; a rerun
gives the same keys."""
import pytest

UNIT = {"unit": "l:test-lv", "part": "local", "root": None, "licence": "test", "corpus_repo": "test",
        "retrieved_from": "https://example.invalid/bulk", "commit": "0" * 40}
FILES = {"index.txt": b"pre.md\npt-001.md\npt-002.md\n",
         "pre.md": "Ministru kabineta noteikumi Nr. 1\n\nIzdoti saskaņā ar likumu.\n".encode(),
         "pt-001.md": "1. Pirmais punkts.\n".encode(),
         "pt-002.md": "2. Otrais punkts.\n\n2.1. apakšpunkts;\n\n2.2. apakšpunkts.\n".encode()}
ROW = {"act_id": "a/1", "corpus_path": "a/1", "title": "t", "official_url": None, "stated": 2, "stated_pre": 0}


def _build(files=FILES, row=ROW):
    from compiler.frontends.landprov import adapter
    return adapter.build_act(UNIT, row, files)


def _path(nodes, n):
    by = {m["node_key"]: m for m in nodes}
    p = []
    while n.get("parent_key"):
        p.append(n["ord"])
        n = by[n["parent_key"]]
    return list(reversed(p))


def test_keys_are_the_core_contract():
    ident = pytest.importorskip("compiler.frontends.landprov.ident")
    from compiler.ids import keys as K
    from compiler.ids.canon import is_key
    out = _build()
    t = out["tree"][0]
    r = out["rendition"][0]
    assert is_key(r["rendition_id"], "rendition")
    comps = [(th, rc) for th, rc in r["ext"]["components"]]
    assert r["rendition_id"] == K.rendition_key(t["build_spec"]["expression"], r["format"], comps)
    bs = t["build_spec"]["digests"]
    assert sorted(bs) == sorted(K.BUILD_SPEC_FIELDS)
    assert t["tree_id"] == K.tree_key(t["work"], t["build_spec"]["expression"], r["rendition_id"], bs)
    nodes = out["node"]
    root = [n for n in nodes if not n.get("parent_key")]
    assert len(root) == 1 and root[0]["node_key"] == K.node_key(t["tree_id"], [])
    assert t["root_key"] == root[0]["node_key"]
    for n in nodes:
        assert n["node_key"] == K.node_key(t["tree_id"], _path(nodes, n))
    assert any(len(_path(nodes, n)) >= 2 for n in nodes)        # a grandchild is checked too
    assert ident.KEY_SPEC.startswith("identity/1@" + ident.PIN)


def test_rerun_same_keys():
    pytest.importorskip("compiler.frontends.landprov.ident")
    a, b = _build(), _build()
    assert [n["node_key"] for n in a["node"]] == [n["node_key"] for n in b["node"]]
    assert a["tree"][0]["tree_id"] == b["tree"][0]["tree_id"]


def test_finish_uses_core_content_and_subtree_keys():
    pytest.importorskip("compiler.frontends.landprov.ident")
    from compiler.frontends.landprov import run
    from compiler.ids import keys as K
    from glcv.bundle import Bundle
    out = _build()
    b = Bundle(manifest={"key_spec": "x"}, tables={k: v for k, v in out.items() if not k.startswith("_")},
               blobs=out["_blobs"])
    run.finish(b)
    nodes = b.rows("node")
    kids = {}
    for n in nodes:
        kids.setdefault(n.get("parent_key"), []).append(n)
    for n in nodes:
        ch = [(c["kind"], c["subtree_key"]) for c in sorted(kids.get(n["node_key"], []), key=lambda c: c["ord"])]
        assert n["content_key"].startswith("c:") and n["subtree_key"].startswith("b:")
        assert n["subtree_key"] == K.subtree_key(n["content_key"], n["kind"], ch,
                                                 not_read=run.not_read(n))
