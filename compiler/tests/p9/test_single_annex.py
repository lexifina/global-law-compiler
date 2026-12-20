from collections import Counter
from hashlib import sha256
from types import SimpleNamespace

from compiler.frontends.multilang.adapter import _be_text


def leaves(text):
    data = text.encode()
    nodes = _be_text('t', 'root', sha256(data).hexdigest(), data, text, 'fr',
                     {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                     {'_seen': {}}, SimpleNamespace(node_key=lambda t, p: str(p)), Counter())
    parts = []
    prev = 0
    for n in nodes:
        for _, a, b, _ in n['segments']:
            assert prev <= a < b and not data[prev:a].strip()
            parts.append((n['kind'], data[a:b].decode()))
            prev = b
    assert not data[prev:].strip()
    return parts


def test_single_annex():
    t = 'Vu le décret. Arrête : Article unique. A.\n\nNamur, le 9 mars 2012.\n\nAnnexe : pièces\n\nTableau'
    assert leaves(t) == [('recital', 'Vu le décret.'), ('enacting_words', 'Arrête :'),
                         ('provision', 'Article unique. A.'), ('signature', 'Namur, le 9 mars 2012.'),
                         ('annex', 'Annexe : pièces\n\nTableau')]
    assert len(leaves(t.replace('Arrête', '« Arrête').replace('A.', 'A. »'))) == 1
    assert len(leaves(t.replace('Namur, le 9 mars 2012.', 'Prose.'))) == 1
    assert leaves('# Décret\n\n' + t)[1:] == leaves(t)
