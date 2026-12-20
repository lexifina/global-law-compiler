"""Detector stream must use the same address space as the emitted store."""
import pytest
from compiler.frontends.courts2 import census as cs
from compiler.tests.courts2.test_courts2 import build, rec, TEXTS


@pytest.mark.parametrize('court', TEXTS)
def test_census_rows_equal_emitted_nodes(court):
    src = TEXTS[court]
    bundle, _ = build(court, [rec(court, court + '-sample', src)])
    tree, = bundle.rows('tree')
    data, actual = cs.project(court, src.encode(), tree['work'], tree['build_spec']['expression'])
    assert data == src.encode()
    expected = [{k: v for k, v in row.items() if k not in ('content_key', 'subtree_key')}
                for row in bundle.rows('node')]
    assert actual == expected


def test_exclude_before_opening(tmp_path):
    for path in ['br-tst', 'hr-vsrh', 'tr-danistay']:
        (tmp_path / path).mkdir()
    (tmp_path / 'hr-vsrh/SEALED.md').touch()
    with pytest.raises(ValueError):
        cs.path(tmp_path, 'hr-vsrh', 'case')
    with pytest.raises(ValueError):
        cs.path(tmp_path, 'br-tst', '../../outside')
    with pytest.raises(ValueError):
        cs.path(tmp_path, 'other', 'case')


def test_leaf_coverage():
    def rows(*ranges):
        return [{'kind': 'paragraph', 'segments': [['key', s, e, None]]} for s, e in ranges]
    data = 'a\n b'.encode()
    assert not cs.lost(data, rows((0, 1), (3, 4)))
    assert cs.lost(data, rows((0, 1)))
    assert cs.lost(data, rows((0, 4), (3, 4)))
    assert cs.lost(data, rows((3, 4)))
