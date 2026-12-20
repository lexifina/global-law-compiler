"""Printed Portuguese paragraph numbers require corroborating neighbours."""
import pytest
from compiler.frontends.courts import adapter, ident


@pytest.mark.parametrize('court', ['pt-sta', 'pt-stj', 'pt-tc'])
def test_roman_dash(tmp_path, court):
    starts = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']
    lines = ['## Sumário'] + [s + ' - A decisão foi proferida.' for s in starts]
    lines += ['Texto.', 'I - Inicial.', 'III - Outra.', 'IIII - Inválido.']
    raw = '\n\n'.join(lines).encode()
    out = {}
    row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
    adapter.emit(out, court, row, court + '/doc.md', raw, ident.Minter(str(tmp_path / 'r')), 'test')
    labels = {raw[a:b].decode(): n.get('label_raw') for n in out['node']
              if n['kind'] == 'paragraph' for _, a, b, *_ in n['segments']}
    assert [labels[line] for line in lines[-3:]] == [None] * 3
    assert [labels[line] for line in lines[1:-4]] == starts
