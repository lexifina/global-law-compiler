"""Identity core contract keys (compiler.ids tracked, from main at the pin)."""
import hashlib, os, sys
import pytest
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
for p in (ROOT, os.path.join(ROOT, "compiler", "tests"), HERE):
    sys.path.insert(0, p)
ids = pytest.importorskip("compiler.ids.keys")
from compiler.frontends.pdffam import idkeys                     # noqa: E402
from pdffam.test_adapter import DOC, rec, bundle_of, failed              # noqa: E402
from pdffam.test_extract import make_pdf                                 # noqa: E402

h = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()


def test_pin_and_spec():
    assert idkeys.IDS_PIN == "c60e59fd418ea62772caaee6437e8d972193f0ea"
    assert idkeys.REF_SPEC.endswith("@" + idkeys.IDS_PIN)


def test_synthetic_vector():
    r = ids.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    t = ids.tree_key("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    root = "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"
    assert ids.node_key(t, []) == root
    assert idkeys.node_key(t, [1]) == root
    assert idkeys.node_key(t, [1, 1]) != root
    assert idkeys.node_key(t, [1, 2, 1]) == ids.node_key(t, [2, 1])


def _tree(pdf):
    b, st = bundle_of([(pdf, rec(pdf))])
    return b, st


def test_core_keys_in_output():
    pdf = make_pdf(DOC)
    b, st = _tree(pdf)
    assert not failed(b), failed(b)
    t = b.rows("tree")[0]
    tid = t["tree_id"] if "tree_id" in t else t.get("id")
    nodes = b.rows("node")
    by = {n["node_key"]: n for n in nodes}
    roots = [n for n in nodes if n["parent_key"] is None]
    assert len(roots) == 1 and roots[0]["node_key"] == ids.node_key(tid, []) == t["root_key"]

    def path(n):
        p = []
        while n["parent_key"] is not None:
            p.insert(0, n["ord"])
            n = by[n["parent_key"]]
        return p
    for n in nodes:
        assert n["node_key"] == ids.node_key(tid, path(n))
    sp = t["build_spec"]
    assert tid == ids.tree_key(sp["work"], sp["expression"], t["rendition"], sp["digests"])


def test_rerun_same_keys():
    pdf = make_pdf(DOC)
    a, _ = _tree(pdf)
    b, _ = _tree(pdf)
    ka = sorted(n["node_key"] for n in a.rows("node"))
    kb = sorted(n["node_key"] for n in b.rows("node"))
    assert ka == kb and len(set(ka)) == len(ka)


def test_ids_tracked_from_main():
    """Rebase on main: compiler/ids is tracked (taken from main), not an untracked copy."""
    import subprocess
    out = subprocess.run(["git", "-C", ROOT, "ls-files", "compiler/ids/keys.py"],
                         capture_output=True, text=True).stdout.strip()
    assert out == "compiler/ids/keys.py"
