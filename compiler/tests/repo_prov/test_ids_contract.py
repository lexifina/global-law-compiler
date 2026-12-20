"""Keys of F-repo-prov against the identity core's contract (compiler.ids.keys at the pinned commit):
root path [], first child [1], tree id recomputed from the row, rendition from its components,
content and subtree keys recomputed, the same keys on a rerun. Synthetic act folders only."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests"))

from compiler.ids import keys as K                                  # noqa: E402
from compiler.frontends.repo_prov import adapter, ids, run         # noqa: E402
from test_folder import make, emit, rec                            # noqa: E402

def H(s):
    return __import__("hashlib").sha256(s.encode("utf-8")).hexdigest()


def test_synthetic_values_of_the_core():
    r = K.rendition_key("e", "plain_text", [(H("x"), "copy@1")])
    t = K.tree_key("w", "e", r, {s: H(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert ids.node_key(t, []) == "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"


def _paths(nodes):
    by = {n["node_key"]: n for n in nodes}
    out = {}
    for n in nodes:
        p, cur = [], n
        while cur.get("parent_key"):
            p.append(cur["ord"])
            cur = by[cur["parent_key"]]
        out[n["node_key"]] = list(reversed(p))
    return out


def _check(one, tid):
    nodes = [n for n in one["node"] if n["tree_id"] == tid]
    tree = [t for t in one["tree"] if t["tree_id"] == tid][0]
    root = [n for n in nodes if not n.get("parent_key")]
    assert len(root) == 1 and root[0]["ord"] == 1
    assert tree["root_key"] == root[0]["node_key"] == K.node_key(tid, [])
    for k, p in _paths(nodes).items():
        assert k == K.node_key(tid, p)
    first = [n for n in nodes if n.get("parent_key") == root[0]["node_key"] and n["ord"] == 1]
    assert first and first[0]["node_key"] == K.node_key(tid, [1])
    rend = [r for r in one["rendition"] if r["rendition_id"] == tree["rendition"]][0]
    assert rend["rendition_id"] == K.rendition_key(rend["expression"], rend["format"],
                                                   [tuple(c) for c in rend["components"]])
    d = tree["build_spec"]["digests"]
    assert set(d) == set(K.BUILD_SPEC_FIELDS)
    assert tid == K.tree_key(rend["work"], tree["build_spec"]["expression"], tree["rendition"], d)
    return nodes


def test_folder_tree_follows_the_contract(tmp_path):
    root, rel = make(tmp_path)
    one, tid, st = emit(root, rel)
    nodes = _check(one, tid)
    assert len(nodes) > 3


def test_file_tree_follows_the_contract(tmp_path):
    p = tmp_path / "a.md"
    data = "# Title\n\n## Article 1\n\nText one.\n\n## Article 2\n\nText two.\n".encode()
    p.write_bytes(data)
    r = rec(str(tmp_path), "a.md")
    one = {}
    tid, st = adapter.emit(one, r, data, ids, "dev")
    nodes = _check(one, tid)
    assert [x for x in one["rendition"]][0]["format"] == "marked_text"
    assert len(nodes) >= 3


def test_content_and_subtree_keys_recompute(tmp_path):
    root, rel = make(tmp_path)
    one, tid, st = emit(root, rel)
    from glcv import checks
    from glcv.bundle import Bundle
    b = run.finish(Bundle(manifest={"key_spec": ids.REF_SPEC, "releasable": False, "run": "dev"},
                          tables={k: v for k, v in one.items() if not k.startswith("_")},
                          blobs=one.get("_blobs", {})))
    ix = checks.Index(b)
    for n in ix.nodes:
        assert n["content_key"] == K.content_key(ix.own_words(n))
        unread = n.get("quality") in ("unread", "span_only") or n["kind"] in ("formula", "figure", "unparsed")
        kids = [(c["kind"], c["subtree_key"]) for c in ix.children.get(n["node_key"], [])]
        assert n["subtree_key"] == K.subtree_key(n["content_key"], n["kind"], kids, not_read=unread)


def test_rerun_gives_the_same_keys(tmp_path):
    root, rel = make(tmp_path)
    a, ta, _ = emit(root, rel)
    b, tb, _ = emit(root, rel)
    assert ta == tb
    assert [n["node_key"] for n in a["node"]] == [n["node_key"] for n in b["node"]]
