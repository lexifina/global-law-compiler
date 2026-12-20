"""A terminal, separately signed pair of titled explanations in a CVDR ordinance."""
import pytest
from .test_listed_chapters import NL
from .test_ordinals import read
from .test_approved_annex import tree


TAIL = '''Aldus besloten in de openbare vergadering van de raad.

De griffier,

De voorzitter,

Algemene toelichting Verordening maatschappelijke voorzieningen 2026

De verordening regelt de melding.

Artikelsgewijze toelichting verordening maatschappelijke voorzieningen

HOOFDSTUK 1: BEGRIPPEN

Artikel 1. Begrippen

Hier worden de begrippen toegelicht.

HOOFDSTUK 2 TOEGANG

Artikel 2 en 3. Melding

Artikel 4.1.1. Jeugdwet bevat een verwijzing naar een andere bepaling.

Artikel 4 Slot

De keuze is nader toegelicht.'''
TEXT = NL + '\n\n' + TAIL
UNIT = 'l:nl-example'


def test_no_duplicate_provisions_or_signature():
    rows = read(UNIT, TEXT)
    assert len([1 for k, _, t in rows if k == 'provision']) == 4
    assert any(k == 'furniture' and t == TAIL.split('\n\nAlgemene')[0] for k, _, t in rows)
    assert not any('Aldus besloten' in t for k, _, t in rows if k == 'provision')


def test_chapters_and_paired_note_are_independent():
    rows = read(UNIT, TEXT)
    heads = [t for k, _, t in rows if k == 'heading']
    assert heads.count('HOOFDSTUK 1: BEGRIPPEN') == 2
    assert 'HOOFDSTUK 2 TOEGANG' in heads
    assert len([h for h in heads if 'toelichting' in h]) == 2
    assert any(k == 'note' and t.startswith('Artikel 2 en 3.') and 'Artikel 4.1.1.' in t
               for k, _, t in rows)
    assert not any(k == 'note' and t.startswith('Artikel 4.1.1.') for k, _, t in rows)


def test_note_parentage():
    rows = tree(TEXT, UNIT)
    root, = [n for n in rows if n['kind'] == 'division' and n.get('ext', {}).get('role') == 'explanatory']
    chapters = [n for n in rows if n['kind'] == 'division' and n['parent_key'] == root['node_key']]
    assert [n['ext']['step'] for n in chapters] == ['chap:1', 'chap:2']
    assert [n['kind'] for n in rows if n['parent_key'] == chapters[1]['node_key']] == ['heading', 'note', 'note']


@pytest.mark.parametrize('before,after', [
    ('Aldus besloten', 'Voorgesteld'), ('De griffier,', 'Ter toelichting'),
    ('De voorzitter,', 'Ter toelichting'), ('Algemene toelichting', 'Inleiding'),
    ('Artikelsgewijze toelichting', 'Nota'), ('voorzieningen 2026', 'voorzieningen elders 2026'),
    ('Artikel 2 en 3.', 'Artikel 2 en 4.'), ('Artikel 4 Slot', 'Artikel 5 Slot'),
    ('Artikel 1. Begrippen', 'Artikel 2. Begrippen'), ('HOOFDSTUK 1:', 'HOOFDSTUK 3:'),
    ('HOOFDSTUK 2 ', 'HOOFDSTUK 1 '), ('De keuze', '## Section 5\n\nDe keuze'),
    ('De keuze', 'Bijlage 3\n\nDe keuze'), ('Aldus besloten', '“Aldus besloten'),
    ('Aldus besloten', '“Voorstel:\n\nAldus besloten'),
    ('Hier worden', '‘Hier worden'), ('Hier worden', 'Hier staat: “Hier worden'),
    ('Hier worden', 'Er staat ‘term’ of ‘“tekst. ‘Of’ hier worden'),
    ('De verordening', '“De verordening'), ('Artikel 4 Slot', 'Artikel 4 Slot\n\nArtikel 5'),
    ('voorzieningen\n', 'voorzieningen 2025\n'), ('De keuze', 'ARTIKEL 1\n\nDe keuze'),
    ('\n\nDe griffier,', '\nDe griffier,'), ('\n\nHOOFDSTUK 2', '\nHOOFDSTUK 2'),
])
def test_not_a_confirmed_terminal_pair(before, after):
    rows = tree(NL + '\n\n' + TAIL.replace(before, after), UNIT)
    assert not any(n.get('ext', {}).get('role') == 'explanatory' for n in rows)


@pytest.mark.parametrize('phrase', [
    'Hier staat ‘vraag’ of ‘de melding. ‘Of’ kan ook ‘en’ zijn.',
    "Zie het begrip ''woonvoorzieningen'' (hierboven).",
])
def test_inline_single_quotes_in_explanation(phrase):
    t = TEXT.replace('Hier worden de begrippen toegelicht.', phrase)
    rows = read(UNIT, t)
    assert len([k for k, _, _ in rows if k == 'provision']) == 4
    assert any(k == 'note' and phrase in s for k, _, s in rows)
