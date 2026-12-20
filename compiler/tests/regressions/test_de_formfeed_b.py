"""FLAG-20333: check across segment ends, not only complete lines in leaves."""
import pytest


@pytest.mark.parametrize('mid,expected', [(b'\f7', 'furniture'), (b'Seite 7', 'paragraph')])
def test_page_edge(mid, expected):
    adapter = pytest.importorskip('compiler.frontends.courts.adapter')
    from compiler.frontends.courts.ident import Minter
    data = b'Gruende\n\nNach der Beweis-\n' + mid + b'\n\naufnahme im Verfahren.'
    out = {}
    row = dict(decision_id='doc', source='snapshot commit ' + 'b' * 40)
    adapter.emit(out, 'de-bgh', row, 'de-bgh/doc.md', data, Minter(), 'test')
    pos = data.index(b'7')
    assert min((b - a, n['kind']) for n in out['node']
               for _, a, b, *_ in n['segments'] if a <= pos < b)[1] == expected
