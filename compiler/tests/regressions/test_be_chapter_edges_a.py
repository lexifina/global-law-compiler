"""French-language structural boundaries in the 108de04f Belgian sample."""
from collections import Counter
from hashlib import sha256
from types import SimpleNamespace

import pytest


def owners(text, token, lang='fr'):
    from compiler.frontends.multilang.adapter import _be_text
    data = text.encode()
    keys = SimpleNamespace(node_key=lambda tree, path: str(path))
    nodes = _be_text('t', 'root', sha256(data).hexdigest(), data, text, lang,
                     {'langs': ('fr', 'nl', 'de'), 'prefix': 'p:be-'}, 'w', 'x',
                     {'_seen': {}}, keys, Counter())
    pos = data.index(token.encode())
    return [n['kind'] for n in nodes for _, s, e, _ in n['segments'] if s <= pos < e]


def pending(number):
    return pytest.mark.xfail(reason=f'FLAG-{number}', raises=AssertionError)


@pytest.mark.parametrize('text, token', [
    ('Art. 1. A.\n\nCHAPITRE II. - Tests\n\nArt. 2. B.', 'CHAPITRE'),
    pytest.param('Nous avons arrete et arretons : CHAPITRE Ier Echelles\n\nArticle 1er.A.',
                 'CHAPITRE', marks=pending(10276)),
    pytest.param('Art. 7. A.\n\n<a name="LNK0004" href="#LNKR0004">TITRE 2.</a> - Obligations\n\n'
                 '<a name="LNK0005" href="#LNKR0005">CHAPITRE 1er.</a> - Demande\n\nArt. 8. B.',
                 'TITRE', marks=pending(10277)),
    pytest.param('Art. 14. Consensus. CHAPITRE VIII. - Disposition finale\n\nArt. 15. A.',
                 'CHAPITRE', marks=pending(10278)),
    pytest.param('Art. 3. 1999-2000. CHAPITRE II. - Interruption\n\nArt. 4. A.',
                 'CHAPITRE', marks=pending(10278)),
])
def test_division(text, token):
    assert owners(text, token, lang='fr') == ['heading']


@pending(10279)
def test_annex_outside_signature():
    text = ('Art. 1. A.\n\nPromulguons le présent décret.\n\n'
            'Publication. Annexe Commission paritaire CHAPITRE Ier - Champ\n\nArt. 1. B.')
    assert owners(text, 'Promulguons') == ['signature']
    assert owners(text, 'Annexe') in (['heading'], ['annex'])


@pending(10280)
def test_unique_article_not_whole_act():
    text = ('Vu le décret. Arrête : Article unique. A.\n\nNamur, le 9 mars 2012.\n\n'
            'Annexe : valeurs de référence')
    assert owners(text, 'Article unique') == ['provision']
    assert owners(text, 'Annexe') in (['heading'], ['annex'])


def test_prose_division_reference():
    text = ('Art. 3. Les mots « CHAPITRE II. - Interruption » sont supprimés.\n\n'
            'Art. 4. A.')
    assert owners(text, 'CHAPITRE') == ['provision']


@pytest.mark.parametrize('lang, subject, label, verb', [
    ('fr', 'Les mots', 'CHAPITRE II. - Description', 'sont remplacés.'),
    ('nl', 'De woorden', 'HOOFDSTUK II. - Beschrijving', 'worden vervangen.'),
    ('de', 'Die Worte', 'KAPITEL II - Beschreibung', 'werden ersetzt.'),
])
@pytest.mark.parametrize('quoted', [False, pytest.param(True, marks=pending(10283))])
def test_paragraph_inside_word_replacement(lang, subject, label, verb, quoted):
    prefix = f'{subject} «' if quoted else 'A.'
    suffix = f'» {verb}' if quoted else ''
    text = f'Art. 1. {prefix}\n\n{label}{suffix}\n\nArt. 2. B.'
    assert owners(text, label, lang) == ['provision' if quoted else 'heading']


@pytest.mark.parametrize('lang, subject, label, verb', [
    ('fr', 'Les mots', 'CHAPITRE II. - Description', 'sont remplacés.'),
    ('nl', 'De woorden', 'HOOFDSTUK II. - Beschrijving', 'worden vervangen.'),
    ('de', 'Die Worte', 'KAPITEL II - Beschreibung', 'werden ersetzt.'),
])
@pending(10283)
def test_ascii_quote_crosses_break(lang, subject, label, verb):
    text = f'Art. 1. {subject} " \n\n{label} " {verb}\n\nArt. 2. Fin.'
    assert owners(text, label, lang) == ['provision']
