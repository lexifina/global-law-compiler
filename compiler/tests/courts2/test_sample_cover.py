"""FLAG-20200: a court directory without shards, or shards whose decisions are not exactly the
drawn sample of that court, block the bundle."""
import json, os, sys
import pytest
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "frontends", "courts2")]
import b1  # noqa: E402

SAMPLE = {"br-tst": ["a1", "a2"], "hr-vsrh": ["b1"], "tr-danistay": ["c1", "c2"]}


def _make(tmp, drop_shard=None, ids=None):
    with open(os.path.join(tmp, "sample.txt"), "w") as f:
        for c in sorted(SAMPLE):
            for i in SAMPLE[c]:
                f.write("%s\t%s\n" % (c, i))
    ids = ids or {}
    for d in ("trees", "rerun"):
        for c in b1.COURTS3:
            cd = os.path.join(tmp, d, c); os.makedirs(cd)
            if drop_shard == (d, c):
                continue
            sd = os.path.join(cd, "s00"); os.makedirs(sd)
            json.dump(dict(commit="a" * 40, worktree_dirty=False), open(os.path.join(sd, "manifest.json"), "w"))
            json.dump(ids.get((d, c), SAMPLE[c]), open(os.path.join(sd, "ids.json"), "w"))


def _read(sd):
    return json.load(open(os.path.join(sd, "ids.json")))


def test_exact_sample_passes(tmp_path):
    _make(str(tmp_path))
    b1.shard_commits(str(tmp_path), "a" * 40)
    b1.sample_coverage(str(tmp_path), read=_read)


@pytest.mark.parametrize("odd", [("trees", "tr-danistay"), ("rerun", "hr-vsrh")])
def test_empty_court_directory_rejects(tmp_path, odd):
    _make(str(tmp_path), drop_shard=odd)
    with pytest.raises(SystemExit):
        b1.shard_commits(str(tmp_path), "a" * 40)
    with pytest.raises(SystemExit):
        b1.sample_coverage(str(tmp_path), read=_read)


@pytest.mark.parametrize("ids", [["c1"], ["c1", "c2", "c3"], ["c1", "c1"], ["c1", "x9"]])
def test_decisions_not_the_draw_reject(tmp_path, ids):
    _make(str(tmp_path), ids={("rerun", "tr-danistay"): ids})
    with pytest.raises(SystemExit):
        b1.sample_coverage(str(tmp_path), read=_read)
