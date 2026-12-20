"""Publisher-specific residuals from the gazette full-frame screen."""
import pytest
from compiler.frontends.common.boundaries import split_points
from compiler.frontends.gazette.adapter import printed_lines
from compiler.tests.gazette.test_absorption import rows
from compiler.tests.gazette.test_jorf_boundaries import PAIR


@pytest.mark.parametrize('numbers', ['๑๒', '12'])
def test_decimal_labels(numbers):
    a, b = numbers
    prefix = f'มาตรา {a} เนื้อหา.\n\n'
    text = prefix + f'มาตรา {b} ข้อความ.'
    assert [tuple(p)[:2] for p in split_points(text, 'th', 'TH')] == [(len(prefix.encode()), 'provision')]


@pytest.mark.parametrize('line', ['Fait â Paris, le 2 juin 2002.', 'Fait  le 2 juin 2002.'])
def test_publisher_separator(line):
    assert rows(PAIR + '---\n\n' + line)[-2:] == [('furniture', '---'), ('signature', line)]


FOLIO = 'Bundesgesetzblatt Jahrgang 2009 Teil I Nr. 64, ausgegeben zu Bonn am 20. August 2009'


@pytest.mark.parametrize('end', ['', ' .  2267', ' 22n'])
def test_publisher_header_in_gap(end):
    lines = ['§ 1', 'Wortlaut.', FOLIO+end, '§ 2', 'Wortlaut.']
    chunks = [dict(a=i, b=i+2, path=['art:'+num], context=[]) for i, num in [(0,'1'),(3,'2')]]
    out = printed_lines(lines, chunks)
    assert [(c['a'], c['b'], c['path']) for c in out] == [(0, 2, ['art:1']), (2, 3, ['cont']), (3, 5, ['art:2'])]


def test_merged_masthead_preserves_annex():
    title = 'Anhang 2 zu Artikel 1 Nummer 35'
    out = rows('# Titel\n\n§1\nWortlaut.\n\n' + FOLIO + ' ' + title + '\n\n§2\nText.')
    assert ('furniture', FOLIO) in out
    assert ('annex', title) in out


def test_number_separate_from_continuation():
    page = 'Seite 10 von 17'
    out = rows('# Titel\n\n§1\nWortlaut.\n\n' + FOLIO + '\n\n' + page + '\n\nWeiter.\n\n§2\nText.')
    assert ('furniture', FOLIO) in out
    assert ('furniture', page) in out
    assert ('provision', 'Weiter.') in out


def test_footnote_multiline():
    out = rows(PAIR + '---\n\nFait le 1er janvier 2011.\n\n(1)\n\nNote.')
    assert out[-1] == ('note', '(1)\n\nNote.')


def test_after_last_label():
    from compiler.frontends.gazette.adapter import jorf_parts
    lines = ['Article 1', 'Texte.', '## Article', 'Autre.', '## Article Annexe', 'Annexe.',
             '---', 'Fait le 10 février 2011.', 'Nota. - Note.']
    chunks = [dict(a=0, b=2, path=['art:1'], context=[])]
    out = jorf_parts(lines, 0, chunks)
    assert [c['a'] for c in out] == [0, 2, 4, 6, 7, 8]
    assert out[2]['path'][0].startswith('ann:') and out[4]['path'] == ['sign']
    assert out[5]['note_role'] == 'publication_note'


def test_inside_previous_heading():
    from compiler.frontends.gazette.adapter import jorf_parts
    lines = ['TITRE IV', 'LES DISPOSITIONS', '## Article', 'La mesure prend effet.']
    out = jorf_parts(lines, 0, [dict(a=0, b=4, path=['art:1'], context=[], head_role='division_heading')])
    assert out[0]['b'] == out[1]['a'] == 2 and 'head_role' not in out[1]


def test_intervening_publisher_caption():
    lines = ['Authority', '## 12 CFR Part 107', '## Authority and Issuance', 'For the reasons stated', '§ 107.1 Rule.']
    chunks = [dict(a=i, b=i+1, path=['pre'], context=[]) for i in [0, 4]]
    assert any(c['a'] == 2 and c.get('head_role') == 'issuance' for c in printed_lines(lines, chunks))


def test_lowercase_reference():
    from compiler.frontends.gazette.split import QUOTED_SECTION
    assert QUOTED_SECTION.match("section 126 ``to apply to [this] case''.")


def test_gap_in_open_part(monkeypatch):
    from compiler.frontends.gazette import adapter
    lines = ['§ 1', 'Text.', 'Beginn', FOLIO, 'Fortsetzung.', '§ 2', 'Text.']
    chunks = [dict(a=i, b=i+2, path=['art:'+num], context=['ch:1']) for i,num in [(0, '1'), (5, '2')]]
    monkeypatch.setattr(adapter, 'layout', lambda *_: (lines, {}, [], printed_lines(lines, chunks), False))
    assert ('furniture', FOLIO) in rows('\n'.join(lines))


@pytest.mark.parametrize('gap', [['Nota. - Information.'], ['## Article', 'Corps.']])
def test_marker_in_interior_gap(gap):
    from compiler.frontends.gazette.adapter import jorf_parts
    lines = ['Article 1', 'Corps.', 'Suite.', *gap, 'Article 2', 'Fin.']
    chunks = [dict(a=i, b=i+2, path=['art:'+s], context=[]) for i,s in [(0,'1'),(len(lines)-2,'2')]]
    out = jorf_parts(lines, 0, chunks)
    assert out[0]['b'] == out[1]['a'] == 3
    assert out[1]['b'] == out[2]['a'] == len(lines)-2


def test_title_after_publisher_division():
    from compiler.frontends.gazette.adapter import jorf_parts
    lines = ['Chapitre VI', 'Champ', 'TITRE V', 'MESURES', '## Article', 'Art. 4. - Corps.']
    out = jorf_parts(lines, 0, [dict(a=0, b=2, path=['lead'], context=[], head_role='division_heading'),
                               dict(a=4, b=6, path=['art:4'], context=[])])
    assert any(c['a'] == 2 and c['b'] == 4 and c.get('head_role') for c in out)
