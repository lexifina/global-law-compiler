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


def test_formula_division():
    for formula in ('Nous avons arrete et arretons :', 'Nous avons arrêté et arrêtons :'):
        text = 'Vu le décret, ' + formula + ' CHAPITRE Ier Echelles\n\nArticle 1er.A.'
        assert leaves(text) == [('recital', 'Vu le décret,'), ('enacting_words', formula),
                                ('heading', 'CHAPITRE Ier Echelles'), ('provision', 'Article 1er.A.')]
    text = 'Vu « Nous avons arrete et arretons : CHAPITRE Ier Echelles ».\n\nArticle 1er.A.'
    assert len(leaves(text)) == 2
