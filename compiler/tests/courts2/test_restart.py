"""Work and expression bindings are shared across courts and shards and survive a restart."""
import json, os
import pytest
from compiler.frontends.courts2 import common, run as R
from compiler.tests.courts2.test_ids import built


def test_default_namespace_shared_across_courts():
    rows = [r for b, _ in built() for r in b.rows("rendition")]
    assert len({r["work"] for r in rows}) == len(rows) == 6
    assert len({r["expression"] for r in rows}) == 6


def test_restart_and_cross_court(tmp_path):
    path = str(tmp_path / "registry.jsonl")
    first = common.Minter(path)
    pair = first.work_expr("br-tst/fixture")
    assert first.work_expr("br-tst/fixture") == pair
    second = common.Minter(path)
    assert second.work_expr("br-tst/fixture") == pair
    other = second.work_expr("hr-vsrh/fixture")
    assert set(other).isdisjoint(pair)
    third = common.Minter(path)
    assert third.work_expr("hr-vsrh/fixture") == other
    assert third.work_expr("br-tst/fixture") == pair


def test_missing_binding_store_fails_closed(tmp_path):
    path = str(tmp_path / "registry.jsonl")
    common.Minter(path).work_expr("tr-danistay/x")
    os.remove(path + ".bind.jsonl")
    with pytest.raises(ValueError, match="binding_store_missing"):
        common.Minter(path)


def test_binding_conflict_fails(tmp_path):
    path = str(tmp_path / "registry.jsonl")
    m = common.Minter(path)
    a = m.work_expr("tr-danistay/a"); b = m.work_expr("tr-danistay/b")
    with open(path + ".bind.jsonl", "a") as f:
        f.write(json.dumps(dict(decision="tr-danistay/a", work=b[0], expression=b[1])) + "\n")
    with pytest.raises(ValueError):
        common.Minter(path)


def test_repartition_same_keys(tmp_path):
    from compiler.tests.courts2.test_ids import rec, TEXTS
    c = sorted(TEXTS)[0]
    recs = [rec(c, "%s-%d" % (c, i), TEXTS[c]) for i in (1, 2, 3)]
    p1 = str(tmp_path / "r1.jsonl"); p2 = str(tmp_path / "r2.jsonl")
    m1 = common.Minter(p1)
    b, _ = R.build_shard(c, recs, "run-x", m1)
    whole = sorted(t["tree_id"] for t in b.rows("tree"))
    parts = []
    for part in (recs[:1], recs[1:]):
        bb, _ = R.build_shard(c, part, "run-x", common.Minter(p2))
        parts += [t["tree_id"] for t in bb.rows("tree")]
    assert sorted(parts) == whole


def test_suffix_loss_fails_closed(tmp_path):
    # FLAG-20167: a bind file that lost its last row must not let a restart remint.
    import pytest
    from compiler.frontends.courts2.common import Minter
    path = str(tmp_path / "r")
    m = Minter(path)
    m.work_expr("hr-vsrh/a")
    m.work_expr("tr-danistay/b")
    f = tmp_path / "r.bind.jsonl"
    f.write_bytes(f.read_bytes().splitlines(keepends=True)[0])
    # the chained head (FLAG-20183) catches the lost suffix first; the mint count check is behind it
    with pytest.raises(ValueError, match="binding_(head|incomplete)"):
        Minter(path)


def test_complete_store_reopens(tmp_path):
    from compiler.frontends.courts2.common import Minter
    path = str(tmp_path / "r")
    m = Minter(path)
    a, b = m.work_expr("hr-vsrh/a"), m.work_expr("tr-danistay/b")
    n = Minter(path)
    assert (n.work_expr("hr-vsrh/a"), n.work_expr("tr-danistay/b")) == (a, b)
