"""A match budget should not split prose into a heading and a word suffix."""
from tlogb_known import unchanged
import pytest


@pytest.mark.parametrize('size', [15, pytest.param(190, marks=pytest.mark.xfail(unchanged('frontends/courts'), raises=AssertionError, reason='FLAG-20193 on 75039bed'))])
def test_inline_disposition_end(tmp_path, monkeypatch, size):
    from compiler.frontends.courts import adapter, ident
    monkeypatch.setattr(adapter.inventory, 'ROOT', str(tmp_path))
    out = {}
    row = dict(decision_id='a', fetched_at='2026-12-14T00:00:00Z')
    text = 'Texto ' * 60 + 'fim. Ante o exposto, ' + 'decido ' * 2 + 'a' * size + '.'
    raw = text.encode()
    adapter.emit(out, 'br-stj', row, 'a.txt', raw, ident.Minter(), 'r')
    assert any(n['kind'] == 'operative_part' for n in out['node'])
    for n in out['node']:
        if n['kind'] == 'heading':
            for _, _, z, _ in n['segments']:
                assert not (raw[:z].decode()[-1].isalpha() and
                            raw[z:].decode()[:1].isalpha())
