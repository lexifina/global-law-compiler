"""Occurrence and tree keys come from the pinned identity core (compiler/ids, tools/fetch_core_id.sh):
root path is empty, a child of the root is [i], every key recomputes from the stored rows alone."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from compiler.ids import keys as K
from compiler.frontends.fmx import adapter
from compiler.tests.fmx.test_adapter import _build, REC, DOC


def _paths(nodes):
    """ord path of every node from parent_key/ord of the stored rows (root: empty)."""
    by = {n["node_key"]: n for n in nodes}
    out = {}
    for n in nodes:
        p, x = [], n
        while x.get("parent_key"):
            p.append(x["ord"])
            x = by[x["parent_key"]]
        out[n["node_key"]] = list(reversed(p))
    return out


def test_root_and_child_node_keys():
    b, _ = _build()
    t = b.rows("tree")[0]
    nodes = b.rows("node")
    root = [n for n in nodes if not n.get("parent_key")]
    assert len(root) == 1 and root[0]["node_key"] == t["root_key"] == K.node_key(t["tree_id"], [])
    kids = [n for n in nodes if n.get("parent_key") == t["root_key"]]
    assert kids and all(n["node_key"] == K.node_key(t["tree_id"], [n["ord"]]) for n in kids)
    for nk, p in _paths(nodes).items():
        assert nk == K.node_key(t["tree_id"], p)


def test_tree_rendition_acquisition_keys():
    b, _ = _build()
    t, r, a = b.rows("tree")[0], b.rows("rendition")[0], b.rows("acquisition")[0]
    assert r["format"] == adapter.FORMAT == "publisher_structured"
    assert r["rendition_id"] == K.rendition_key(r["expression"], r["format"], [(r["text"], adapter.RECIPE)])
    spec = {k: t["build_spec"]["digests"][k] for k in K.BUILD_SPEC_FIELDS}
    assert spec == adapter.build_spec()
    assert t["work"] == r["work"] and t["rendition"] == r["rendition_id"]
    assert t["tree_id"] == K.tree_key(t["work"], t["build_spec"]["expression"], r["rendition_id"], spec)
    assert a["acquisition_id"] == K.acquisition_key(a["source_sha256"], a["holding"], a["path"],
                                                    "retrieved_at", a["retrieved_at"])


def test_content_and_subtree_keys():
    b, _ = _build()
    from glcv.checks import Index
    ix = Index(b)
    for n in ix.nodes:
        assert n["content_key"] == K.content_key(ix.own_words(n))
        kids = ix.children.get(n["node_key"], [])
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        assert n["subtree_key"] == K.subtree_key(n["content_key"], n["kind"],
                                                 [(c["kind"], c["subtree_key"]) for c in kids], not_read=unread)


def test_two_members_same_zip_distinct_trees():
    """Two main members of one zip with different text: distinct renditions, trees and node keys."""
    out = {}
    other = DOC.replace(b"Annex article.", b"Annex article two.")
    t1, _ = adapter.emit(out, REC, DOC, set(), K, "run-test", "a.xml", multi=True)
    t2, _ = adapter.emit(out, REC, other, set(), K, "run-test", "b.xml", multi=True)
    assert t1 != t2 and len({r["rendition_id"] for r in out["rendition"]}) == 2
    assert len({a["acquisition_id"] for a in out["acquisition"]}) == 2
    nk = [n["node_key"] for n in out["node"]]
    assert len(nk) == len(set(nk))
