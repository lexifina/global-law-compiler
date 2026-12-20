"""Publisher separators, unnumbered blocks and the ends of signing blocks."""
import pytest
from compiler.tests.gazette.test_absorption import rows, LEAD, AUTH, PART, FILED

HEADER = ('# Arrêté\n\n- Nature : Arrete\n- Origine : JORF\n'
          '- Légifrance : https://example.invalid/jorf/id/JORFTEXT12345\n\n')
PAIR = HEADER + 'Arrête :\n\n## Article 1\n\nCorps.\n\n## Article 2\n\nFin.\n\n'
SIGN = 'Fait à Paris, le 24 décembre 2014.\n\nPour le ministre :\n\nSignature'
NOTA = 'Nota. - Les pièces peuvent être consultées. ' + 'Texte. ' * 36
FOOT = '(1) Le présent accord est entré en vigueur.'


@pytest.mark.parametrize('after', [FOOT, NOTA, FOOT + '\n\n' + NOTA])
@pytest.mark.parametrize('before', [PAIR, HEADER + '## Article\n\nFin.\n\n', PAIR + '## Annexe\n\nFin.\n\n'])
def test_jorf_signatures(before, after):
    out = rows(before + '---\n\n' + SIGN + '\n\n' + after + '\n')
    assert ('signature', SIGN) in out
    assert all(('note', t.strip()) in out for t in after.split('\n\n'))
    assert not any('---' in s or 'Fait à' in s for k, s in out if k in ('provision', 'annex'))


@pytest.mark.parametrize('place', ['à Paris', 'au fort'])
def test_lots_of_signers(place):
    sign = SIGN.replace('à Paris', place) + '\n\nLe ministre,\n\nSignature' * 28
    assert ('signature', sign) in rows(PAIR + '---\n\n' + sign)


def test_unnumbered_annex():
    out = rows(HEADER + '## Article\n\nTexte.\n\n## Article Annexe\n\nANNEXE.\n\nCorps.\n\n' + NOTA)
    assert ('provision', '## Article\n\nTexte.') in out
    assert ('annex', '## Article Annexe\n\nANNEXE.\n\nCorps.') in out
    assert ('note', NOTA.strip()) in out


def test_terminal_label_and_division_intro():
    out = rows(PAIR + '## Article\n\nTITRE II\n\nDISPOSITIONS\n\n## Article 3\n\nTexte.\n\n'
               '## Article\n\n---\n\n' + SIGN)
    assert [t for k, t in out if k == 'provision'] == ['## Article 1\n\nCorps.', '## Article 2\n\nFin.',
                                                       '## Article 3\n\nTexte.', '## Article']
    assert any(k == 'heading' and 'TITRE II' in t for k, t in out)


def test_not_a_note_or_signature():
    t = 'Texte. Nota. - Citation.\n\n(1) Condition.\n\nFait à considérer.'
    assert rows(PAIR + t)[-1] == ('provision', '## Article 2\n\nFin.\n\n' + t)


def test_de_folio():
    f = 'Bundesgesetzblatt Jahrgang 2023 Teil I Nr. 101, ausgegeben zu Bonn am 31. August 2023'
    out = rows('# Titel\n\n§1\nWortlaut.\n\n' + f + '\n\n§2\nText.')
    assert ('furniture', f) in out
    assert ('provision', '§1\nWortlaut.') in out


def test_authority_caption():
    out = rows(LEAD + '## Authority and Issuance\n\nThe following applies:\n\n' + PART + AUTH + FILED)
    assert ('heading', '## Authority and Issuance') in out
    assert any('## Authority:' in t for k, t in out if k == 'provision')


def test_discussion_not_section():
    out = rows("# Discussion\n\nTopic.\nSection 27 ``is intended to serve the purpose.''\n\n"
               'PART 9--[AMENDED]\n\nSec. 9.1  Start.\n\nText.\n\nSec. 9.2  End.\n\nText.')
    assert not any('Section 27' in s for k, s in out if k == 'provision')
    assert any('Sec. 9.1' in s for k, s in out if k == 'provision')


@pytest.mark.parametrize('last', ['## Article 2', '## Article 2\n\n', '## Article 2\n\n**Titre**\n'])
def test_empty_body_at_eof(last):
    assert ('provision', last.strip()) in rows(HEADER + '## Article 1\n\nCorps.\n\n' + last)


BG = ('# Gesetz\n\n- Fundstelle: BGBl. I\n\n## Text\n\n'
      'Text aus der Textschicht der PDF-Ausgabe, ungeprüft; zweispaltige Seiten erscheinen verschränkt.\n\n')
FOLIO = 'Bundesgesetzblatt Jahrgang 2008 Teil I Nr. 20, ausgegeben zu Bonn am 1. April 2008     481'


@pytest.mark.parametrize('intro', ['Inhalt.', 'Artikel 1\nWörter.\nArtikel 2\nSatz.',
                                   'Artikel 1\nSatz.               Wort\n§1\nArtikel 2\nSchluss.'])
def test_column_folio(intro):
    out = rows(BG + intro + '\n' + FOLIO + '\nFortsetzung.')
    assert ('furniture', FOLIO) in out
    assert sum('Fortsetzung.' in t for k, t in out) == 1
    assert not any('Fortsetzung.' in t for k, t in out if k == 'furniture')


def test_de_last_date_not_citation():
    closing = 'Berlin, den 3. April 2008\nDer Bundesminister'
    out = rows(BG + 'Artikel 1\nVorschrift.\nArtikel 2\nDas Gesetz tritt in Kraft.\n' + closing)
    assert ('signature', closing) in out
    assert ('provision', 'Artikel 2\nDas Gesetz tritt in Kraft.') in out


@pytest.mark.parametrize('text, closing', [
    ('§ 1\nText.', 'Bonn, den 1. Mai 2020'),
    ('Article 1\nTexte.', 'Fait à Paris, le 2 mars 2021.'),
])
def test_unwrapped_terminal(text, closing):
    assert rows(text + '\n\n' + closing) == [('provision', text), ('signature', closing)]


def test_nonterminal_date_line():
    text = '§ 1\nText.\n\nBonn, den 1. Mai 2020\n\n§ 2\nText.'
    assert [k for k, _ in rows(text)] == ['provision', 'provision']
