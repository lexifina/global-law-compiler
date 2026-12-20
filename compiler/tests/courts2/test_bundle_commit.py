"""FLAG-20197: the bundle refuses shards built from another commit or a dirty worktree."""
import json, os, sys
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", "..", "frontends", "courts2")]
import b1  # noqa: E402


def _tree(tmp, commit, dirty=False, odd=None):
    for d in ("trees", "rerun"):
        for c in b1.COURTS3:
            sd = os.path.join(tmp, d, c, "s00"); os.makedirs(sd)
            m = dict(commit=commit, worktree_dirty=dirty)
            if odd == (d, c):
                m["commit"] = "0" * 40
            json.dump(m, open(os.path.join(sd, "manifest.json"), "w"))


def _rejects(tmp, commit):
    try:
        b1.shard_commits(str(tmp), commit); return False
    except SystemExit:
        return True


def test_same_commit_passes(tmp_path):
    _tree(tmp_path, "a" * 40)
    assert not _rejects(tmp_path, "a" * 40)


def test_other_commit_in_primary_or_rerun_rejects(tmp_path):
    for i, odd in enumerate([("trees", "hr-vsrh"), ("rerun", "tr-danistay")]):
        t = tmp_path / str(i); _tree(t, "a" * 40, odd=odd)
        assert _rejects(t, "a" * 40), odd


def test_dirty_rejects(tmp_path):
    _tree(tmp_path, "a" * 40, dirty=True)
    assert _rejects(tmp_path, "a" * 40)
