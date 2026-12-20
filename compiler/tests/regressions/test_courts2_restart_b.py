"""Publication identity is shared across court calls and survives restarts."""
from compiler.frontends.courts2.common import Minter
from compiler.tests.courts2.test_ids import built


def test_default_shard_namespace():
    rows = [r for b, _ in built() for r in b.rows('rendition')]
    assert len(rows) == 6
    assert len({r['work'] for r in rows}) == 6
    assert len({r['expression'] for r in rows}) == 6


def test_restart(tmp_path):
    path = str(tmp_path / 'registry')
    first = Minter(path)
    pair = first.work_expr('br-tst/fixture')
    assert first.work_expr('br-tst/fixture') == pair
    second = Minter(path)
    assert second.work_expr('br-tst/fixture') == pair
    assert second.work_expr('hr-vsrh/fixture')[0] != pair[0]
