"""FLAG-20183: the bind file must prove the original decision -> (work, expression) pairing.

Same check as the regression suite's durable-pair test, for courts2.common, plus append and frozen cases."""
import json
from pathlib import Path

import pytest

from compiler.frontends.courts2.common import Minter


@pytest.mark.parametrize('swap', [None, 'expression', 'decision', 'work'])
def test_durable_decision_pair(tmp_path, swap):
    path = str(tmp_path / 'registry')
    writer = Minter(path)
    expected = {i: writer.work_expr(i) for i in ('case:a', 'case:b')}
    assert len(set(expected.values())) == 2
    assert Minter(path).seen == expected
    if swap:
        file = Path(path + '.bind.jsonl')
        a, b = map(json.loads, file.read_text().splitlines())
        a[swap], b[swap] = b[swap], a[swap]
        file.write_text(''.join(json.dumps(row, sort_keys=True) + '\n' for row in (a, b)))
        with pytest.raises(ValueError):
            Minter(path)
        return
    restarted = Minter(path)
    assert {i: restarted.work_expr(i) for i in expected} == expected


def test_append_after_restart_keeps_chain(tmp_path):
    path = str(tmp_path / 'registry')
    m = Minter(path)
    a = m.work_expr('case:a')
    m2 = Minter(path)
    b = m2.work_expr('case:b')
    m3 = Minter(path)
    assert m3.seen == {'case:a': a, 'case:b': b}


def test_rewritten_chain_without_head_fails(tmp_path):
    path = str(tmp_path / 'registry')
    m = Minter(path)
    m.work_expr('case:a')
    Path(path + '.bind.head').unlink()
    with pytest.raises(ValueError, match='binding_head'):
        Minter(path)


def test_frozen_store_refuses_new_decisions(tmp_path):
    path = str(tmp_path / 'registry')
    m = Minter(path)
    a = m.work_expr('case:a')
    f = Minter(path, frozen=True)
    assert f.work_expr('case:a') == a
    with pytest.raises(ValueError, match='binding_frozen'):
        f.work_expr('case:new')
