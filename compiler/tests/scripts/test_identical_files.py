"""Two files with identical bytes in one act (two deleted articles, a duplicated folder) give two
distinct trees, a bijective source map and clean structural checks."""
import os
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, ".."))
sys.path.insert(0, os.path.join(ROOT, "tests"))

from compiler.frontends.scripts import b1, idkeys  # noqa: E402
from glcv import checks  # noqa: E402
from glcv.bundle import Bundle  # noqa: E402

TXT = "（刪除）\n".encode("utf-8")
FILES = ["law/1929/J0080001/article/105.md", "law/1929/J0080001/article/383.md"]


def _bundle():
    out, sample, stats = {}, [], []
    for f in FILES:
        rec = dict(unit="n:tw", file=f, act="law/1929/J0080001", gid="zh-Hant/1", root="/r", commit=None,
                   licence="not_recorded", print_derived=False, retrieved_at="2026-12-16T00:00:00Z")
        tid, A, th, work = b1.build_tree(out, rec, TXT)
        b1.nodes(out, tid, A, th, b1.read_marks(rec["gid"], A, rec["unit"]), rec, work)
        sample.append(("n:tw\t" + f, rec, TXT))
        stats.append(dict(id="n:tw\t" + f, tree_id=tid))
    blobs = out.pop("_blobs"); out.pop("_texts", None)
    b = Bundle(manifest={"key_spec": b1.KEY_SPEC, "releasable": False, "run": "t",
                         "inventory": sorted(r["source_sha256"] for r in out["source"])}, tables=out, blobs=blobs)
    return b1.finish(b), sample, stats


def test_identical_bytes_distinct_trees():
    b, sample, stats = _bundle()
    tids = [t["tree_id"] for t in b.tables["tree"]]
    assert len(tids) == 2 and len(set(tids)) == 2
    keys = [n["node_key"] for n in b.tables["node"]]
    assert len(keys) == len(set(keys))
    m = b1.source_map(sample, stats)
    assert len({r["id"] for r in m}) == len({r["tree_id"] for r in m}) == len(m) == 2


def test_identical_bytes_checks_pass():
    b, _, _ = _bundle()
    res = checks.run_all(b)
    res = res[0] if isinstance(res, tuple) else res
    bad = {r["check"]: r["examples"][:2] for r in res if not r["ok"]}
    assert not bad, bad


@pytest.mark.skipif(not idkeys.AVAILABLE, reason="pinned identity core not checked out")
def test_identical_bytes_keys_bind():
    b, _, _ = _bundle()
    res = b1.bind_keys(b, idkeys.ids)
    assert not res.errors, res.errors
    assert res.counts.get("persisted_differs", 0) == 0, res.counts


ART = "\u7b2c\u4e00\u689d\n\u672c\u6cd5\u4f9d\u61b2\u6cd5\u5236\u5b9a\u4e4b\u3002\n".encode("utf-8")


@pytest.mark.skipif(not idkeys.AVAILABLE, reason="pinned identity core not checked out")
@pytest.mark.parametrize("files", [FILES, ["acts/2015/031/my/my/my/my/section-086.md", "acts/2015/031/my/my/section-086.md"]])
def test_identical_provisions_reach_resolver(files):
    """Identical bytes with a provision in each: the crosswalk sees two renditions, not one tree
    twice (crosswalk_order); both provisions get a key, the same one (new, then kept)."""
    global FILES
    old, FILES = FILES, files
    try:
        out = {}
        for f in files:
            rec = dict(unit="n:tw", file=f, act="law/1929/J0080001", gid="zh-Hant/1", root="/r", commit=None,
                       licence="not_recorded", print_derived=False, retrieved_at="2026-12-16T00:00:00Z")
            tid, A, th, work = b1.build_tree(out, rec, ART)
            b1.nodes(out, tid, A, th, b1.read_marks(rec["gid"], A, rec["unit"]), rec, work)
        blobs = out.pop("_blobs"); out.pop("_texts", None)
        b = b1.finish(Bundle(manifest={"key_spec": b1.KEY_SPEC, "releasable": False, "run": "t",
                                       "inventory": sorted(r["source_sha256"] for r in out["source"])},
                             tables=out, blobs=blobs))
        assert len({r["rendition_id"] for r in b.tables["rendition"]}) == 2
        res = b1.bind_keys(b, idkeys.ids)
        assert not res.errors, res.errors
        # same work, version and address: the second rendition keeps the first one's key
        assert res.counts.get("resolver_new", 0) == 1 and res.counts.get("resolver_kept", 0) == 1, res.counts
        assert sum(1 for v in res.node.values() if v.get("p")) == 2
    finally:
        FILES = old
