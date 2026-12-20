"""Publisher keys come from the identity core (compiler.ids at the pinned commit, fetched untracked by
compiler/frontends/publisher/fetch_ids.sh). Runs under pytest or as a plain script."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "compiler", "tests")); sys.path.insert(0, ROOT)
from compiler.ids import keys as K
from compiler.frontends.publisher import idkeys as I, adapter as A, labels as L

T = "a" * 64


def _tree():
    d = I.build_spec_digests(A.IMPL, "publisher-akn-0.1.0", L.GRAMMAR)
    r = I.rendition_id("2020-01-01", T, "publisher-akn-0.1.0")
    return I.tree_id("w:it/x", "2020-01-01", r, d), r, d


def test_spec_four_digests():
    _, r, d = _tree()
    assert set(d) == set(K.BUILD_SPEC_FIELDS) and all(len(v) == 64 for v in d.values())
    assert I.recipe("publisher-akn-0.1.0") == "publisher-akn@0.1.0"
    assert r == K.rendition_key("2020-01-01", "publisher_structured", [(T, "publisher-akn@0.1.0")])


def test_tree_from_core():
    t, r, d = _tree()
    assert t == K.tree_key("w:it/x", "2020-01-01", r, d)
    # a changed digest is a new tree; the same inputs the same tree
    d2 = dict(d, adapter="b" * 64)
    assert I.tree_id("w:it/x", "2020-01-01", r, d2) != t
    assert I.tree_id("w:it/x", "2020-01-01", r, d) == t


def test_root_path_is_empty():
    t, _, _ = _tree()
    assert I.node_key(t, [1]) == K.node_key(t, [])
    assert I.node_key(t, [1, 1]) == K.node_key(t, [1])
    assert I.node_key(t, [1, 3, 2]) == K.node_key(t, [3, 2])
    assert len({I.node_key(t, p) for p in ([1], [1, 1], [1, 2], [1, 1, 1])}) == 4
    for bad in ([], [2], [0, 1]):
        try:
            I.node_key(t, bad)
        except ValueError:
            continue
        raise AssertionError(bad)


def test_undated_expression():
    assert I.expression("") == "undated" and I.expression(None) == "undated" and I.expression("2001") == "2001"
    r = I.rendition_id("", T, "publisher-akn-0.1.0")
    assert r == I.rendition_id("undated", T, "publisher-akn-0.1.0")


def test_subtree_and_content():
    c = I.content_key("a  b")
    assert c == K.content_key("a  b")
    leaf = I.subtree_key(c, False, [], "point")
    assert leaf == K.subtree_key(c, "point", [], not_read=False)
    up = I.subtree_key(c, True, [("point", 1, leaf)], "provision")
    assert up == K.subtree_key(c, "provision", [("point", leaf)], not_read=True)
    assert up != I.subtree_key(c, False, [("point", 1, leaf)], "provision")


def test_acquisition_commit_or_release():
    a = I.acquisition_id(T, "h", "p", "3249e7d0", None)
    assert a == K.acquisition_key(T, "h", "p", "commit", "3249e7d0")
    b = I.acquisition_id(T, "h", "p", None, "c" * 64)
    assert b == K.acquisition_key(T, "h", "p", "release", "c" * 64)
    assert a != b and I.acquisition_id(T, "h", "q", "3249e7d0", None) != a


def test_manifest_key_spec():
    assert I.REF_SPEC == "identity/1@" + I.IDS_PIN


def test_known_answer_vector():
    # acceptance lead's synthetic vector (23:18Z): h(s) = sha256 hex of UTF-8 s
    import hashlib
    h = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
    r = K.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    t = K.tree_key("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    root = "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"
    assert K.node_key(t, []) == root and I.node_key(t, [1]) == root
    assert I.node_key(t, [1, 1]) == K.node_key(t, [1]) != root


if __name__ == "__main__":
    for k, f in sorted(globals().items()):
        if k.startswith("test_") and callable(f):
            f(); print("pass", k)
