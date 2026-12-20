"""Signed terminal CVDR commentary is not a second set of enacted articles."""
import pytest
from .test_approved_annex import tree
from .test_ordinals import read


UNIT = 'l:nl-example'
MARK = '## Toelichting (nota-toelichting)'
BODY = '''# Regeling

Hoofdstuk 1. Bereik

## Section 1.1

Artikel 1.1 Begrippen

Gebied van toepassing.

Hoofdstuk 2. Melding

## Section 2.1.1

Artikel 2.1.1 Bodemonderzoek

Een melding wordt ingediend.

## Section 2.1.2

Artikel 2.1.2 Gebruiksvoorwaarden

Voorwaarden worden gesteld.

Hoofdstuk 3. Slot

## Section 3.1

Artikel 3.1 Slot

Dit is de slotbepaling.

'''
SIGN = '''Aldus besloten in de openbare vergadering van de raad.

De griffier,

De voorzitter,

'''
NOTES = MARK + '''

Nota-toelichting

Toelichting op de Model-verordening

Hoofdstuk 1 Bereik

Algemeen deel.

Artikel 1.1 Begrippen

Artikel 5.10 Wabo geeft de regels aan.

Hoofdstuk 2 Melding

Dit hoofdstuk gaat over de melding.

Paragraaf 2.1 Gegevens

Artikel 2.1.1 Bodemonderzoek

Wijze van melden.

Artikel 2.1.2 Gebruiksvoorwaarden

De voorwaarden worden besproken.

Hoofdstuk 3 Slot

Alle artikelen zijn toegelicht.'''
TEXT = BODY + SIGN + NOTES


def test_chapter_and_paragraph_notes():
    rows = read(UNIT, TEXT)
    assert [label for k, label, t in rows if k == 'provision'] == [
        'Artikel 1.1', 'Artikel 2.1.1', 'Artikel 2.1.2', 'Artikel 3.1']
    assert ('furniture', None, SIGN.rstrip()) in rows
    assert ('heading', None, MARK) in rows
    assert [t for k, _, t in rows if k == 'note' and t.startswith('Artikel')] == [
        'Artikel 1.1 Begrippen\n\nArtikel 5.10 Wabo geeft de regels aan.',
        'Artikel 2.1.1 Bodemonderzoek\n\nWijze van melden.',
        'Artikel 2.1.2 Gebruiksvoorwaarden\n\nDe voorwaarden worden besproken.']
    assert [t for k, _, t in rows if k == 'heading' and t in NOTES and t.startswith(('Hoofdstuk', 'Paragraaf'))] == [
        'Hoofdstuk 1 Bereik', 'Hoofdstuk 2 Melding', 'Paragraaf 2.1 Gegevens', 'Hoofdstuk 3 Slot']


def explanation(rows):
    return [r for r in rows if r['kind'] == 'division' and r.get('ext', {}).get('step') == 'expl']


def test_explanation_resets_context_after_signed_attachment():
    rows = tree(BODY + 'Bijlage 1\n\nTabel met gegevens.\n\n' + SIGN + NOTES, UNIT)
    root, = explanation(rows)
    children = [r for r in rows if r['parent_key'] == root['node_key'] and r['kind'] == 'division']
    assert [c['ext']['step'] for c in children] == ['chap:1', 'chap:2', 'chap:3']
    para, = [r for r in rows if r['parent_key'] == children[1]['node_key'] and r['kind'] == 'division']
    assert para['ext']['step'] == 'sect-group:2.1'
    assert [r['kind'] for r in rows if r['parent_key'] == para['node_key']] == ['heading', 'note', 'note']


@pytest.mark.parametrize('src,bad', [
    ('Aldus besloten', 'Op voorstel'), ('De griffier,', 'Bestuur'), ('De voorzitter,', 'Bestuur'),
    ('Aldus besloten', '“Ontwerp:\n\nAldus besloten'), ('## Toelichting', '## Andere'),
    ('Toelichting op de Model', 'Voorgesteld Model'), ('Hoofdstuk 2 Melding', 'Hoofdstuk 1 Melding'),
    ('Hoofdstuk 3 Slot', 'Hoofdstuk 4 Slot'), ('Hoofdstuk 3 Slot', 'Hoofdstuk 3 is van kracht.'),
    ('Paragraaf 2.1', 'Paragraaf 2.4'), ('Paragraaf 2.1', 'Paragraaf 1.1'),
    ('Wijze van melden.', '“Wijze van melden.'), ('Algemeen deel.', '‘Algemeen deel.'),
    ('Wijze van melden.', '## Section 4.2'), ('Wijze van melden.', 'Bijlage 1'),
    ('Wijze van melden.', 'Aldus besloten.'), ('Algemeen deel.', 'Artikel 1.8 Data'),
    ('Algemeen deel.', 'Artikel 1.1 Begrippen'), ('Algemeen deel.\n\nArtikel 1.1 Begrippen\n\nArtikel 5.10 Wabo geeft de regels aan.\n\n', ''),
    ('De voorwaarden worden besproken.', 'Artikel 3.1 Slot'),
    ('\n\nHoofdstuk 2 Melding', '\nHoofdstuk 2 Melding'),
])
def test_ambiguous_subsequent_text(src, bad):
    assert src in SIGN + NOTES
    assert not explanation(tree(BODY + (SIGN + NOTES).replace(src, bad), UNIT))


def test_other_locale():
    assert not explanation(tree(TEXT, 'l:be-test'))


FLAT = '''# Regeling

## Section 1

Artikel 1 Melding

De aanvraag wordt ingediend.

## Section 2

Artikel 2 Citeertitel

Deze regeling wordt aangehaald als: Regeling aanvraag.

Aldus vastgesteld in de vergadering van 18-07-2017.

De secretaris,

De burgemeester,

''' + MARK + '''

Toelichting op de Regeling aanvraag

Toelichting artikel 1, lid 1, sub a:

Het formulier.

Toelichting artikel 1, lid 1, sub b

De dagtekening.

Toelichting artikel 2

De citeertitel.'''


def test_plain_commentary_with_repeated_references():
    rows = read(UNIT, FLAT)
    assert [(k, t) for k, _, t in rows if k == 'note' and t.startswith('Toelichting artikel')] == [
        ('note', 'Toelichting artikel 1, lid 1, sub a:\n\nHet formulier.'),
        ('note', 'Toelichting artikel 1, lid 1, sub b\n\nDe dagtekening.'),
        ('note', 'Toelichting artikel 2\n\nDe citeertitel.')]
    assert any(k == 'furniture' and t.startswith('Aldus') and t.endswith('burgemeester,') for k, _, t in rows)
    assert ('heading', None, MARK) in rows
    assert not any('Aldus' in t or 'Toelichting' in t for k, _, t in rows if k == 'provision')


@pytest.mark.parametrize('src,bad', [
    ('lid 1, sub b', 'is niet vereist.'), ('Toelichting artikel 2', 'Toelichting artikel 3'),
    ('Toelichting artikel 2', 'Toelichting artikel 1'), ('De secretaris,', 'De griffier,'),
    ('Het formulier.', '“Het formulier.'), ('De dagtekening.', 'Hoofdstuk 2 Toegang'),
    ('Het formulier.', '## Section 4'), ('De dagtekening.', 'Bijlage 2'),
    ('Het formulier.\n\n', ''), ('Aldus vastgesteld', 'Ongewijzigd'),
])
def test_ambiguous_references(src, bad):
    assert not explanation(tree(FLAT.replace(src, bad), UNIT))


EXTRACT = 'Citaat uit deze uitspraak:\n\n‘het eerste deel.\n\n‘het tweede deel.'
ASIDE = 'Dit is het gevolg. (‘Een toelichting volgt).'


@pytest.mark.parametrize('passage', [EXTRACT, ASIDE, EXTRACT + '\n\n‘Het besluit’\n\n' + ASIDE])
def test_marked_extract_and_parenthesis(passage):
    rows = tree(TEXT.replace('Algemeen deel.', passage), UNIT)
    assert len(explanation(rows)) == 1
    assert len([r for r in rows if r['kind'] == 'provision']) == 4


@pytest.mark.parametrize('passage', [EXTRACT.split('\n\n‘het tweede')[0],
                                     EXTRACT.replace('uitspraak', 'vergadering'),
                                     EXTRACT.replace('‘het tweede', '“het tweede'),
                                     ASIDE.replace(').', '.'), ASIDE.replace(' (‘', ' ‘'),
                                     EXTRACT + '\n\n‘Geen citaat.'])
def test_open_quotation(passage):
    assert not explanation(tree(TEXT.replace('Algemeen deel.', passage), UNIT))


@pytest.mark.parametrize('passage', [EXTRACT, ASIDE])
def test_closer_beyond_next_heading(passage):
    text = TEXT.replace('Algemeen deel.', passage).replace('Wijze van melden.', 'Wijze van melden.’')
    assert not explanation(tree(text, UNIT))


def test_municipal_title_echo():
    text = FLAT.replace('als: Regeling aanvraag.', 'als: Regeling aanvraag gemeente\n\nStad')
    assert explanation(tree(text, UNIT))
    assert not explanation(tree(text.replace('aanvraag gemeente', 'aanvraag provincie'), UNIT))


def test_parenthesised_ellipsis():
    text = TEXT.replace('Algemeen deel.', ASIDE.replace(' volgt', ' (..) volgt'))
    assert explanation(tree(text, UNIT))
    assert not explanation(tree(text.replace('(..)', '((..)'), UNIT))


@pytest.mark.parametrize('later', ['Artikel 4.1 Nieuw voorschrift.', 'BIJLAGE 1', 'ARTIKEL 9',
                                    'Artikel 4.1 Treedt in werking.', 'Afdeling 3'])
def test_possible_enactment_after_explanation(later):
    assert not explanation(tree(TEXT + '\n\n' + later + '\n\nDit treedt in werking.', UNIT))


def test_no_reference_addresses():
    from .test_corekeys import build
    from .test_adapter import rec, all_pass
    b, _ = build([(rec('doc', unit=UNIT), ('---\ntitle: Orden\n---\n\n' + TEXT + '\n').encode())])
    all_pass(b)
    notes = {r['node_key'] for r in b.rows('node') if r['kind'] == 'note'}
    assert len(notes) > 3 and len(b.rows('occurrence')) >= 4
    assert not notes.intersection(r['node'] for r in b.rows('occurrence'))
