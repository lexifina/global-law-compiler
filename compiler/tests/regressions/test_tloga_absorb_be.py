"""BE edge screen: interior markers are candidates, child-owned text is not."""
import pytest

A = pytest.importorskip('compiler.tests.shared.absorb')


@pytest.mark.parametrize('marker,split', [
    pytest.param(m, child, marks=() if child or m.startswith('Donné') else
                 pytest.mark.xfail(reason='FLAG-10322', raises=AssertionError))
    for child in (True, False) for m in [
    'Donné à Bruxelles, le 1er mars 2001.',
    '### Enig.',
    '4 SEPTEMBRE 2023. - Arrêté royal modifiant le règlement',
    ]
])
def test_transfer(marker, split):
    intro = 'Besluit :\n\n' if marker.startswith('#') else 'Article 1. Texte.\n\n'
    raw = (intro + marker + '\n\nDe tekst.\n').encode()
    start = len(intro.encode())
    rows = [dict(node_key='p', kind='provision', segments=[['blob', 0, len(raw)]])]
    if split:
        rows.append(dict(node_key='q', parent_key='p', kind='heading', segments=[['blob', start, len(raw)]]))
    hits = A.scan_tree(rows, lambda _: raw)
    assert any(h.node_key == 'p' and h.offset == start for h in hits) == (not split)
