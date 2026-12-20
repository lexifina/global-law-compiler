"""verify4 16 Dec 03:03Z: a root that drops a white-space-only tail (an LF) or head passes the shared
C03_replay, which strips both ends. C03_replay_exact rejects it; clean court trees pass it."""
import copy
import pytest
from compiler.tests.courts2.test_ids import rec, TEXTS, R
from compiler.frontends.courts2 import b1, exact


def shard(c, text):
    return R.build_shard(c, [rec(c, "%s-%d" % (c, i), text + str(i)) for i in range(3)], "exact")


@pytest.mark.parametrize("c", sorted(TEXTS))
@pytest.mark.parametrize("edge", ["", "\n", "\r\n", "  \n\n", "\t"])
def test_clean_trees_pass(c, edge):
    b, stats = shard(c, TEXTS[c] + edge)
    r = exact.c03_replay_exact(b)
    assert r["ok"] and r["den"] == 3, r
    assert all(s["valid"] and s["replay"] for s in stats), stats


def _ws_tail(c, edge="\n"):
    # the trailing digit added by shard() goes before the edge white space
    recs = [rec(c, "%s-%d" % (c, i), TEXTS[c] + str(i) + edge) for i in range(3)]
    return R.build_shard(c, recs, "exact")[0]


@pytest.mark.parametrize("c", sorted(TEXTS))
@pytest.mark.parametrize("edge", ["\n", "\r\n", " \n \n"])
def test_ws_tail_trim_rejected(c, edge):
    from glcv.checks import run_all
    b = _ws_tail(c, edge)
    m = copy.deepcopy(b)
    b1.m_root_trim_ws(m)
    shared = {x["check"]: x["ok"] for x in run_all(m)[0]}
    assert exact.c03_replay_exact(b)["ok"]
    r = exact.c03_replay_exact(m)
    assert not r["ok"] and r["den"] - r["num"] == 1, r
    assert "C03_replay" in shared  # the shared check runs (it strips edges, so it may pass)


@pytest.mark.parametrize("c", sorted(TEXTS))
def test_ws_head_trim_rejected(c):
    recs = [rec(c, "%s-%d" % (c, i), "\n " + TEXTS[c] + str(i)) for i in range(2)]
    b = R.build_shard(c, recs, "exact")[0]
    m = copy.deepcopy(b)
    b1.m_root_trim_ws(m)
    assert exact.c03_replay_exact(b)["ok"] and not exact.c03_replay_exact(m)["ok"]


def test_no_opportunity_without_edge_ws():
    c = sorted(TEXTS)[0]
    recs = [rec(c, "x", TEXTS[c].strip() + "9")]
    b = R.build_shard(c, recs, "exact")[0]
    with pytest.raises(b1.NoOpportunity):
        b1.m_root_trim_ws(b)


def test_build_marks_replay_failed(monkeypatch):
    """A tree failing the exact check is invalid and not replayed in stats (REPLAY includes it)."""
    assert "C03_replay_exact" in R.REPLAY
    c = sorted(TEXTS)[0]
    monkeypatch.setattr(R, "court_checks", lambda b: [dict(check="C03_replay_exact", ok=False, num=0, den=1, examples=["x"])])
    _, stats = R.build_shard(c, [rec(c, "y", TEXTS[c])], "exact")
    assert stats[0]["replay"] is False and "C03_replay_exact" in stats[0]["failed_checks"]
