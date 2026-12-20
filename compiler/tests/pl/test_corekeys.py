"""Identity core contract keys for the Polish builder (compiler.ids at the pinned commit,
fetched untracked by compiler/frontends/pl_prov/fetch_ids.sh)."""
import hashlib
import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT.parent))
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT / "frontends" / "pl_prov"))
ids = pytest.importorskip("compiler.ids.keys")
from glcv.bundle import Bundle                     # noqa: E402
from glcv.checks import run_all                    # noqa: E402
from pl_prov import adapter, idkeys                # noqa: E402
import run_bundle as RB                            # noqa: E402
from test_adapter import files, README, A          # noqa: E402


def build(tmp_path, name="b"):
    assert RB.keys is idkeys
    b, stats = RB.build(files(), "run-test", {A: README})
    b.save(str(tmp_path / name))
    return Bundle.load(str(tmp_path / name)), stats


def test_pin_and_spec():
    assert idkeys.IDS_PIN == "6675c9d3df66487db15295d4ee920ee578570330"
    assert idkeys.REF_SPEC.endswith("@" + idkeys.IDS_PIN)
    assert idkeys.CORE is True


def test_synthetic_vector():
    """Counterexample vector published for B1.5 (root is the empty path)."""
    h = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
    r = ids.rendition_key("e", "plain_text", [(h("x"), "copy@1")])
    t = ids.tree_key("w", "e", r, {s: h(s) for s in ("schema", "adapter", "rules", "labels")})
    assert t == "t:d579523d0babc7b63430d7d27041e284cac069e4a6056d3d0c7e35549fca0e97"
    assert ids.node_key(t, []) == "n:df8f4c4fbc4be240b15f3c3fb3407276b4f790766c0df8b502af2b94a59862de"
    assert idkeys.node_key(t, [1]) == ids.node_key(t, [])
    assert idkeys.node_key(t, [1, 2, 1]) == ids.node_key(t, [2, 1])


def test_core_keys_in_output(tmp_path):
    b, stats = build(tmp_path)
    res, _ = run_all(b)
    bad = [(r["check"], r["examples"][:1]) for r in res if not r["ok"]]
    assert not bad, bad
    assert b.manifest.get("key_spec") == idkeys.REF_SPEC
    rend_text = {r["rendition_id"]: r["text"] for r in b.rows("rendition")}
    nodes = b.rows("node")
    by = {n["node_key"]: n for n in nodes}
    trees = b.rows("tree")
    assert trees and len({t["tree_id"] for t in trees}) == len(trees)
    for t in trees:
        sp = t["build_spec"]
        rend = idkeys.rendition_id(sp["expression"], rend_text[t["rendition"]], adapter.PARSER)
        assert t["rendition"] == rend
        assert t["tree_id"] == ids.tree_key(sp["work"], sp["expression"], rend, sp["digests"])
        assert t["root_key"] == ids.node_key(t["tree_id"], [])
    roots = [n for n in nodes if n["parent_key"] is None]
    assert {n["node_key"] for n in roots} == {t["root_key"] for t in trees}

    def path(n):
        p = []
        while n["parent_key"] is not None:
            p.insert(0, n["ord"])
            n = by[n["parent_key"]]
        return p, n
    tid_of_root = {t["root_key"]: t["tree_id"] for t in trees}
    for n in nodes:
        p, r = path(n)
        assert n["node_key"] == ids.node_key(tid_of_root[r["node_key"]], p)


def test_equal_bytes_two_files_two_trees(tmp_path):
    b, _ = build(tmp_path)
    rends = [r for r in b.rows("rendition") if r["work"].endswith("2004/87")]
    assert len({r["rendition_id"] for r in b.rows("rendition")}) == len(b.rows("rendition"))
    assert rends


def test_rerun_same_keys(tmp_path):
    a, _ = build(tmp_path, "a")
    b, _ = build(tmp_path, "b")
    ka = [(n["node_key"], n["content_key"], n["subtree_key"]) for n in a.rows("node")]
    kb = [(n["node_key"], n["content_key"], n["subtree_key"]) for n in b.rows("node")]
    assert ka == kb and len(set(k[0] for k in ka)) == len(ka)
