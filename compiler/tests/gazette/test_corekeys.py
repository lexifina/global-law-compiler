"""Identity core contract keys (compiler.ids @ pinned commit, fetched untracked by fetch_ids.sh)."""
import hashlib
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
ids = pytest.importorskip("compiler.ids.keys")
from glcv import checks                                       # noqa: E402
from glcv.bundle import Bundle                                # noqa: E402
from compiler.frontends.gazette import adapter, idkeys        # noqa: E402
from compiler.frontends.gazette.run import finish             # noqa: E402
from compiler.tests.gazette.test_adapter import KEYLIST, YAML, rec   # noqa: E402


def build(items):
    out = {}
    stats = [adapter.emit(out, r, d, idkeys, "t") for r, d in items]
    blobs = out.pop("_blobs")
    out.pop("_seen", None)
    b = finish(Bundle(manifest={"key_spec": idkeys.REF_SPEC, "releasable": False, "run": "t"},
                      tables=out, blobs=blobs), idkeys)
    return b, stats


def test_pin_and_spec():
    assert idkeys.IDS_PIN == "c60e59fd418ea62772caaee6437e8d972193f0ea"
    assert idkeys.REF_SPEC.endswith("@" + idkeys.IDS_PIN)
    assert idkeys.recipe(adapter.PARSER) == "gazette@" + adapter.PARSER.split("/", 1)[1]


def test_synthetic_vector():
    """Published counterexample vector (root is the empty path)."""
    h = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
    r = ids.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    t = ids.tree_key("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert ids.node_key(t, []) == "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"
    assert idkeys.node_key(t, [1]) == ids.node_key(t, [])
    assert idkeys.node_key(t, [1, 2, 1]) == ids.node_key(t, [2, 1])


@pytest.mark.parametrize("name,data", [("a1", KEYLIST), ("y1", YAML)])
def test_core_keys_in_output(name, data):
    b, [(tid, st)] = build([(rec(name), data)])
    res, _ = checks.run_all(b)
    bad = [(r["check"], r["examples"][:1]) for r in res if not r["ok"]]
    assert not bad, bad
    t = b.rows("tree")[0]
    sp = t["build_spec"]
    rend = ids.rendition_key(sp["expression"], "marked_text", [(b.rows("rendition")[0]["text"], "gazette@" +
                                                                 adapter.PARSER.split("/", 1)[1])])
    assert t["rendition"] == rend
    assert tid == ids.tree_key(sp["work"], sp["expression"], rend, sp["digests"])
    nodes = b.rows("node")
    by = {n["node_key"]: n for n in nodes}
    root = [n for n in nodes if n["parent_key"] is None]
    assert len(root) == 1 and root[0]["node_key"] == ids.node_key(tid, []) == t["root_key"]

    def path(n):
        p = []
        while n["parent_key"] is not None:
            p.insert(0, n["ord"])
            n = by[n["parent_key"]]
        return p
    for n in nodes:
        assert n["node_key"] == ids.node_key(tid, path(n))
        assert n["content_key"].startswith("c:") and n["subtree_key"].startswith("b:")
    assert st["provisions"] >= 2


def test_line_reading_refused():
    with pytest.raises(ValueError):
        build([(rec("a1", line_shim="pt_md"), KEYLIST)])


def test_rerun_same_keys():
    a, _ = build([(rec("a1"), KEYLIST), (rec("y1"), YAML)])
    b, _ = build([(rec("a1"), KEYLIST), (rec("y1"), YAML)])
    ka = [(n["node_key"], n["content_key"], n["subtree_key"]) for n in a.rows("node")]
    kb = [(n["node_key"], n["content_key"], n["subtree_key"]) for n in b.rows("node")]
    assert ka == kb and len(set(k[0] for k in ka)) == len(ka)
