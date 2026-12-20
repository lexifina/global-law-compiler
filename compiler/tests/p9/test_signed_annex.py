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


def test_signed_annex():
    prefix = 'Art. 1. A.\n\nPromulguons le présent décret.\n\nPublication. '
    title = 'Annexe Commission paritaire '
    chapter = 'CHAPITRE Ier - Champ'
    after = '\n\nArt. 1. B.'
    assert leaves(prefix + title + chapter + after)[1:4] == [
        ('signature', 'Promulguons le présent décret.\n\nPublication.'),
        ('annex', title.strip()), ('heading', chapter)]      # review ruling (18 Dec)
    assert len(leaves(prefix + 'Annexe mentionnée.' + after)) == 3
