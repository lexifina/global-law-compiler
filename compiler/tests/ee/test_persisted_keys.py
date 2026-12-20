"""B1.5: the trees as saved carry the identity core's keys. Reload the saved tables with no sidecar,
recompute every node key from parent edges (root path empty, each step adds its ord) and every
tree, rendition and acquisition key, and resolve every reference. Runs only when GLC_IDS is set."""
import json
import os

import pytest

pytestmark = pytest.mark.skipif(not os.environ.get("GLC_IDS"), reason="GLC_IDS not set")

from compiler.frontends.ee_git import b1, ids_bind

FILES = [("seadused/demo/para-001.md", "# § 1. Pealkiri\n\n(1) Esimene lõige.\n\n(2) Teine lõige.\n".encode()),
         ("seadused/demo/para-002.md", "# § 2. Teine\n\nTeine lõige.\n".encode()),
         ("seadused/other/para-001.md", "# § 1. Pealkiri\n\n(1) Esimene lõige.\n\n(2) Teine lõige.\n".encode()),
         ("seadused/same/para-001.md", "# § 1. Pealkiri\n\n(1) Esimene lõige.\n\n(2) Teine lõige.\n".encode())]


def _saved(tmp_path, files=FILES):
    from glcv.bundle import Bundle
    from compiler.tests.ee.test_ids_bind import _ids
    from compiler.frontends.ee_git.run_bundle import build
    ids = _ids()
    b, _ = build(files, "test")
    spec = ids_bind.build_spec(os.path.dirname(ids_bind.__file__), "ast/1")
    k = b1.bind_keys(b, ids)
    d = str(tmp_path / "trees")
    b1.persist_canonical(b, k, spec).save(d)
    assert not [x for x in os.listdir(tmp_path) if x.endswith(".jsonl")]     # no sidecar
    return ids, b, Bundle.load(d)


def _path(rows, n):
    p = []
    while n["parent_key"] is not None:
        p.append(n["ord"])
        n = rows[n["parent_key"]]
    return n, p[::-1]


def test_saved_node_keys_are_core_keys(tmp_path):
    ids, local, L = _saved(tmp_path)
    K = ids.keys
    rows = {n["node_key"]: n for n in L.rows("node")}
    trees = {t["tree_id"]: t for t in L.rows("tree")}
    assert len(rows) == len(local.rows("node")) > 0
    for n in rows.values():
        root, p = _path(rows, n)
        assert root["tree_id"] == n["tree_id"] and trees[n["tree_id"]]["root_key"] == root["node_key"]
        assert n["node_key"] == K.node_key(n["tree_id"], p)
    for t in trees.values():
        assert t["tree_id"] == K.tree_key(t["work"], t["build_spec"]["expression"], t["rendition"],
                                          t["build_spec"]["core"])
        assert rows[t["root_key"]]["parent_key"] is None
        assert t["root_key"] == K.node_key(t["tree_id"], [])


def test_saved_references_resolve_and_core_keys_match(tmp_path):
    ids, _, L = _saved(tmp_path)
    K = ids.keys
    rend = {r["rendition_id"]: r for r in L.rows("rendition")}
    acq = {a["acquisition_id"]: a for a in L.rows("acquisition")}
    tids = {t["tree_id"] for t in L.rows("tree")}
    for t in L.rows("tree"):
        r = rend[t["rendition"]]
        assert r["work"] == t["work"] and r["expression"] == t["build_spec"]["expression"]
        assert t["acquisition"] in acq
        assert t["rendition"] == K.rendition_key(r["expression"], ids_bind.FORMAT, [(r["text"], ids_bind.RECIPE)])
    for a in acq.values():
        assert a["acquisition_id"] == K.acquisition_key(a["source_sha256"], a["holding"], a["path"], "commit", a["commit"])
    for x in L.rows("text"):
        assert x["acquisition"] in acq
    for n in L.rows("node"):
        assert n["tree_id"] in tids
        if n["kind"] == "provision":
            assert n["provision_key"].startswith("p:") and not n["provision_key"].startswith("p:ee-")
            assert n["expression_key"].startswith("e:")


def test_local_keys_only_under_ext(tmp_path):
    _, local, L = _saved(tmp_path)
    loc = {n["node_key"] for n in local.rows("node")} | {t["tree_id"] for t in local.rows("tree")}
    loc |= {r["rendition_id"] for r in local.rows("rendition")} | {a["acquisition_id"] for a in local.rows("acquisition")}

    def strings(o, inext=False):
        if isinstance(o, dict):
            for k, v in o.items():
                yield from strings(v, inext or k == "ext")
        elif isinstance(o, list):
            for v in o:
                yield from strings(v, inext)
        elif isinstance(o, str) and not inext:
            yield o
    for name, rows in L.tables.items():
        for r in rows:
            bad = [s for s in strings(r) if s in loc or s.startswith(("r:", "acq:", "p:ee-"))]
            assert not bad, (name, bad[:2])
    assert all(n["ext"]["local_node_key"] in loc for n in L.rows("node"))


def test_rerun_saves_equal_bundle(tmp_path):
    _, _, A = _saved(tmp_path / "a")
    _, _, B = _saved(tmp_path / "b")
    assert A.digest() == B.digest()


def test_unbound_node_refuses(tmp_path):
    from compiler.tests.ee.test_ids_bind import _ids
    from compiler.frontends.ee_git.run_bundle import build
    ids = _ids()
    b, _ = build(FILES, "test")
    k = b1.bind_keys(b, ids)
    k.node.pop(sorted(k.node)[0])
    with pytest.raises(ValueError):
        b1.persist_canonical(b, k, ids_bind.build_spec(os.path.dirname(ids_bind.__file__), "ast/1"))
