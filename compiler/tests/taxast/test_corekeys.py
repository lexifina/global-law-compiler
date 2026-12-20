"""Keys from the identity core (compiler.ids.keys at the pin), not a local encoding."""
import hashlib
import json

from compiler.ids import keys as K
from compiler.frontends.taxast import ids, importer

from .conftest import make

def test_pin():
    assert ids.IDS_PIN == "95b771bc3530872d0296dc910f676420b9f1a1b2"
    assert ids.HASH_ENCODING == "identity/1@" + ids.IDS_PIN


def _run(name="xx/t.json"):
    raw, src = make()
    return importer.import_tree(raw, name, "S", src)


def test_root_and_child_paths():
    r = _run()
    t = r["tree"]["tree_id"]
    assert K.is_key(t, "tree")
    root = r["nodes"][0]
    assert root["path"] == () and root["node_key"] == K.node_key(t, [])
    for n in r["nodes"][1:]:
        assert n["node_key"] == K.node_key(t, list(n["path"]))


def test_tree_key_recomputes():
    tr = _run()["tree"]
    assert tr["rendition"] == K.rendition_key(tr["expression"], "plain_text",
                                              [(tr["rendition_text_sha256"], ids.RECIPE)])
    assert tr["rendition_text_sha256"] == tr["text"]["text_sha256"]
    dg = tr["build_spec"]["digests"]
    assert tr["tree_id"] == K.tree_key(tr["work"], tr["expression"], tr["rendition"], dg)


def test_content_and_subtree():
    r = _run()
    by_parent = {}
    for n in r["nodes"]:
        assert n["content_key"].startswith("c:")
        by_parent.setdefault(n["parent_key"], []).append(n)
    for n in r["nodes"]:
        kids = sorted(by_parent.get(n["node_key"], []), key=lambda c: c["ord"])
        want = K.subtree_key(n["content_key"], n["kind"], [(c["kind"], c["subtree_key"]) for c in kids],
                             not_read=n["quality"] != "ok")
        assert n["subtree_key"] == want


def test_rerun_equal_keys():
    a, b = _run(), _run()
    assert a["tree"]["tree_id"] == b["tree"]["tree_id"]
    assert [n["node_key"] for n in a["nodes"]] == [n["node_key"] for n in b["nodes"]]
    assert [n["subtree_key"] for n in a["nodes"]] == [n["subtree_key"] for n in b["nodes"]]


def test_two_files_one_source_two_trees():
    assert _run("xx/a.json")["tree"]["tree_id"] != _run("xx/b.json")["tree"]["tree_id"]


def test_non_nfc_names_are_normalised():
    assert ids.expression_id("S", "ko/\u1107\u1165\u11b8.json") == ids.expression_id("S", "ko/\ubc95.json")
