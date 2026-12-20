"""FLAG-70148: an occurrence key hashes the ord of every step from the root; the root path is empty."""
import os
import runpy

import pytest

pytestmark = pytest.mark.skipif(not os.environ.get("GLC_IDS"), reason="GLC_IDS not set")

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _paths(rows):
    by = {r["node_key"]: r for r in rows}
    out = {}
    for k, r in by.items():
        steps = []
        while r["parent_key"] is not None:
            steps.append(r["ord"])
            r = by[r["parent_key"]]
        out[k] = tuple(reversed(steps))
    return out


def test_every_node_key_follows_parent_edges():
    ee = runpy.run_path(os.path.join(HERE, "test_ids_bind.py"))
    o, _, _, b = ee["run"](ee["FILES"])
    keys = ee["_ids"]().keys
    assert not o.errors
    rows = list(b.rows("node"))
    paths = _paths(rows)
    tk = {k: v["t"] for k, v in o.tree.items()}
    roots = 0
    for r in rows:
        want = keys.node_key(tk[r["tree_id"]], list(paths[r["node_key"]]))
        assert o.node[r["node_key"]]["n"] == want
        if r["parent_key"] is None:
            roots += 1
            assert want == keys.node_key(tk[r["tree_id"]], [])
    assert roots == len(o.tree)
    assert len({v["n"] for v in o.node.values()}) == len(o.node)


def test_published_links_recompute_from_parent_edges():
    from compiler.frontends.ee_git import b1
    ee = runpy.run_path(os.path.join(HERE, "test_ids_bind.py"))
    _, _, _, b = ee["run"](ee["FILES"])
    ids = ee["_ids"]()
    out = b1.bind_keys(b, ids)
    rows = b1.canonical_links(b, out)
    assert len(rows) == len(out.node) and not out.errors
    by_n = {r["n"]: r for r in rows}
    assert len(by_n) == len(rows)
    for r in rows:
        assert r["n"] == ids.keys.node_key(r["t"], r["path"])
        if r["parent_n"] is None:
            assert r["path"] == []
        else:
            p = by_n[r["parent_n"]]
            assert p["t"] == r["t"] and r["path"] == p["path"] + [r["ord"]]
