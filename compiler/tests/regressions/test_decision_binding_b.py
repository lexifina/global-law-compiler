"""A complete set of minted keys is not proof of their original pairings."""
import json
import importlib.util
from pathlib import Path

import pytest


@pytest.mark.parametrize('module', ['courts.ident', 'courts2.common'])
@pytest.mark.parametrize('swap', [None, 'expression', 'decision'])
def test_durable_decision_pair(tmp_path, module, swap):
    name = "compiler.frontends." + module
    if importlib.util.find_spec(name.rsplit(".", 1)[0]) is None:
        pytest.skip("family absent from this branch")
    Minter = importlib.import_module(name).Minter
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
    try:
        restarted = Minter(path)
    except ValueError:
        if swap:
            return
        raise
    assert {i: restarted.work_expr(i) for i in expected} == expected
