"""Distinguish detached captions and continuous margin series from prose."""
from types import SimpleNamespace

import pytest

from compiler.frontends.p6courts import adapter


@pytest.mark.parametrize('court,caption', [
    ('fr-cass', 'Et sur le second moyen :'),
    ('fr-cass', 'PREMIER MOYEN DE CASSATION'),
    ('de-bverwg', 'Rechtsmittelbelehrung'),
    ('pl-nsa', 'I'), ('pl-nsa', 'I.'),
    ('pl-nsa', '1. Wyrok Sądu pierwszej instancji'),
])
def test_detached(court, caption):
    if court == 'pl-nsa':
        if caption.startswith('1'):
            lines = [caption, '1.1. Sąd orzekł.', '1.2. Sąd wskazał.',
                     '2. Skarga kasacyjna', '2.1. Sąd rozpoznał skargę.']
        else:
            lines = [caption, 'Sąd orzekł.', 'I' + caption, 'Skargę złożono.',
                     'II' + caption, 'Naczelny Sąd Administracyjny zważył, co następuje:']
        lines.insert(0, 'UZASADNIENIE')
    elif court == 'de-bverwg':
        lines = ['Gründe', 'Die Revision wird zugelassen.', caption,
                 'Gegen diese Entscheidung ist die Beschwerde zulässig.']
    else:
        lines = ['Sur le premier moyen :', 'Attendu que le moyen est écarté ;',
                 caption, 'Attendu que le moyen est rejeté ;']
    _, _, _, units, groups, _ = adapter.layout(court, '\n\n'.join(lines).encode(), 'text/plain')
    assert [k for _, pairs in groups for i, k in pairs if units[i][2] == caption] == ['heading']


@pytest.mark.parametrize('court,n,text', [('fr-cass', 12, '. La Cour statue.'),
                                          ('de-bverwg', 2, ' Das Gericht entscheidet.')])
def test_continuous(court, n, text):
    first = 'Faits et procédure' if court == 'fr-cass' else 'Gründe'
    lines = [first]
    for i in range(1, n + 1):
        if i == 8:
            lines.append('Réponse de la Cour')
        lines.append(str(i) + text)
    addresses = {}
    data, _, basis, units, groups, _ = adapter.layout(
        court, '\n\n'.join(lines).encode(), 'text/plain', addresses)
    keys = SimpleNamespace(node_key=lambda tid, path: str(path))
    _, _, leaves = adapter.build(keys, 'tree', 'text', data, units,
                                 groups, basis, court, addresses)
    assert [str(leaves[i].get('label_raw')).rstrip('.') for i, unit in enumerate(units)
            if unit[2].endswith(text)] == [str(i) for i in range(1, n + 1)]
