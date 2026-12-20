"""Leader pages agreed by marked body and conclusion; no invented register entries."""
import pytest
from .test_adapter import bundle, all_pass, rec
from compiler.frontends.landact.adapter import as_text


def read(unit, body):
    data = ('---\ntitle: sample\n---\n\n' + body + '\n').encode()
    b, _ = bundle([(rec('a', unit=unit), data)])
    all_pass(b)
    text = as_text(data)
    return [(n['kind'], n.get('label_raw'), '\n'.join(text[a:z].decode() for _, a, z, *_ in n['segments']))
            for n in b.rows('node')]

DE = 'l:de-musterstadt'
ONE = '''HAUPTSATZUNG
Inhalt
I. Ordnung .............. 2
§1 Geltung ................ 2
§ 2 Form der Beratung ........ 2
§ 2a Mitglieder im
Sitzungsraum ........... 3
II. Schluss .............. 3
§ 3 Inkrafttreten ........ 3
Bekanntmachungsvermerk: .... 3
Hinweis: .................. 3

1

Aufgrund von § 4 hat der Rat die
Hauptsatzung beschlossen:

I.   Ordnung

## §1

Geltung
Die Norm gilt.

## § 2

Form der Beratung
Die Fragen

2

sind offen.

## § 2a

Mitglieder im Sitzungs-
raum
Die Mitglieder beraten.

II.    Schluss

## § 3

Inkrafttreten
Das Gesetz tritt morgen in Kraft.

Ausgefertigt, Musterstadt, 01.01.2025
Siegel

Bekanntmachungsvermerk:
Text.
Hinweis:
Hinweistext.

3'''

TITLE = 'Satzung zur Regelung der Kosten der Verwaltung der Stadt\nMusterstadt vom 01.02.2025'
TWO = f'''{TITLE}
Inhalt
§ 1 Zweck ................ 1
§ 2 Betrag ............... 2
§ 3 Inkrafttreten ........ 2
Hinweis: ................. 2
Anlage zu § 2 ............ 3
Kostenverzeichnis ........ 3

Auf Grund von § 4 hat der Stadtrat die folgende Satzung beschlossen:

## § 1 Zweck

Text.

{TITLE}    Seite 1 von 3

## § 2 Betrag

Es gilt die Anlage.

## § 3 Inkrafttreten

Diese Satzung gilt ab morgen.

Musterstadt, den 1. März 2025
Digital qualifiziert gesiegelt

Hinweis:
Mitteilung.

{TITLE}    Seite 2 von 3

Anlage zu § 2

Kostenverzeichnis

Eins 2

{TITLE}    Seite 3 von 3'''


def of(rows, kind):
    return [s for k, _, s in rows if k == kind]


@pytest.mark.parametrize('text', [ONE, TWO])
def test_index_and_formula(text):
    rows = read(DE, text)
    assert any(s.startswith('Inhalt\n') and '......' in s and 'beschlossen' not in s for s in of(rows, 'note'))
    assert of(rows, 'enacting_words') == [text[text.index('Auf'):text.index('beschlossen:')+12]]
    assert len(of(rows, 'provision')) == text.count('## §')
    assert of(rows, 'provision')[-1].endswith(('Kraft.', 'morgen.'))
    assert any(s.startswith('Hinweis:') for s in of(rows, 'note'))
    assert any(s.startswith(('Ausgefertigt', 'Musterstadt, den')) for s in of(rows, 'furniture'))


def test_body_divisions_and_validated_page_numbers():
    rows = read(DE, ONE)
    assert {'I.   Ordnung', 'II.    Schluss'} <= set(of(rows, 'heading'))
    assert [s for s in of(rows, 'furniture') if s.isdigit()] == ['1', '2', '3']
    assert 'Mitglieder im Sitzungs-\nraum' in of(rows, 'heading')
    assert '## § 2\nDie Fragen\nsind offen.' in of(rows, 'provision')
    assert not any('Schluss' in s for s in of(rows, 'provision'))


def test_footers_and_annex():
    rows = read(DE, TWO)
    assert 'Inkrafttreten' in of(rows, 'heading')
    assert of(rows, 'annex') == ['Anlage zu § 2\n\nKostenverzeichnis\n\nEins 2']
    assert [s for s in of(rows, 'furniture') if 'Seite' in s] == [
        f'{TITLE}    Seite {p} von 3' for p in (1, 2, 3)]


@pytest.mark.parametrize('bad', [ONE.replace('§1 Geltung', '§1 Änderung'),
                                 ONE.replace('2a Mitglieder', '2b Mitglieder'),
                                 ONE.replace('II. Schluss', 'II. Anfang'),
                                 ONE.replace('Inhalt', 'Beispiel'), ONE.replace('beschlossen:', 'erörtert:'),
                                 TWO.replace('Anlage zu § 2 ....', 'Anlage zu § 1 ....'),
                                 TWO.replace('Zweck ................ 1', 'Zweck 1'), TWO.replace(' 2 Betrag', ' 1 Betrag', 1)])
def test_do_not_trust_lookalikes(bad):
    assert not any(s.startswith('Inhalt\n') for s in of(read(DE, bad), 'note'))


@pytest.mark.parametrize('bad', [ONE.replace('\n2\n', '\n6\n'), ONE + '\nweiter',
                                 ONE.replace('Sitzungsraum ........... 3', 'Sitzungsraum ........... 2'),
                                 TWO.replace('Seite 2', 'Seite 1'), TWO.replace('02.2025    Seite 2', '01.2025    Seite 2')])
def test_no_guessing_folios(bad):
    assert not any(s.isdigit() or s.startswith('Satzung zur') for s in of(read(DE, bad), 'furniture'))


@pytest.mark.parametrize('opener', ['Aufgrund des § 4', 'Auf Grund der §§ 4 und 9',
                                    'Aufgrund der § 4', 'Der Gemeinderat der Gemeinde Musterstadt'])
def test_alternate_enactments(opener):
    words = opener + ' hat am 12.12.2024 die'
    text = ONE.replace('Inhalt\n', 'Inhaltsverzeichnis\n').replace('Aufgrund von § 4 hat der Rat die', words)
    rows = read(DE, text)
    assert of(rows, 'enacting_words') == [words + '\nHauptsatzung beschlossen:']
    assert any(s.startswith('Inhaltsverzeichnis\n') for s in of(rows, 'note'))
    assert [s for s in of(rows, 'furniture') if s.isdigit()] == ['1', '2', '3']


@pytest.mark.parametrize('opener', ['Der Gemeinderat der Gemeinde Musterstadt empfiehlt die',
                                    'Der Gemeinderat der Gemeinde Musterstadt hat vorgeschlagen die',
                                    'Aufgrund der Empfehlung des Rats wurde die'])
def test_do_not_match_deliberations(opener):
    rows = read(DE, ONE.replace('Aufgrund von § 4 hat der Rat die', opener))
    assert not any(s.startswith('Inhalt\n') for s in of(rows, 'note'))
