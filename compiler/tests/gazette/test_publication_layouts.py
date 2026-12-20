"""Transitions in plain Register notices, shared treaty pages and nested titles."""
import pytest
from compiler.tests.gazette.test_absorption import rows, FILED
from compiler.tests.gazette.test_jorf_boundaries import HEADER, BG


@pytest.mark.parametrize('inline', [True, False])
def test_plain_notice(inline):
    lead = ('[Federal Register Volume 63]\n\nAGENCY: Research Office\n\nACTION: Final rule.\n\n'
            'SUMMARY: Amendments.\n\nDATES: Effective on publication.\n\n')
    cap = 'SUPPLEMENTARY INFORMATION:'
    body = 'Discussion of the changes.'
    out = rows(lead + cap + (' ' if inline else '\n\n') + body + '\n\n' + FILED + '\n')
    assert any(k == 'preamble' and 'AGENCY:' in s and 'SUMMARY:' in s for k, s in out)
    assert all('AGENCY:' not in s for k, s in out if k == 'provision')
    assert any(k == 'provision' and body in s for k, s in out)
    assert inline or ('heading', cap) in out


@pytest.mark.parametrize('intro', ['Abkommen', 'Vertrag'])
def test_attachment_on_same_page(intro):
    lead = ('Bekanntmachung\ndes deutschen Abkommens\nVom 1. April 1998\n'
            'Der Vertrag wird nachstehend veröffentlicht.\nBonn, den 3. April 1998\nDas Amt\n')
    body = intro + '\nzwischen den Staaten\nüber die Zusammenarbeit\nText             Zweite Spalte\n'
    out = rows(BG + lead + body)
    assert any(k == 'signature' and s.startswith('Bonn, den') for k, s in out)
    assert any(k in ('note', 'heading') and s.startswith(intro + '\n') for k, s in out)
    assert not any('Zweite Spalte' in s and k in ('signature', 'provision') for k, s in out)


def test_crossing_title_levels():
    a, b = '## Section 1 : Règles', '### Sous-section 1 : Dispositions générales'
    out = rows(HEADER + '## Article 1\n\nCorps.\n\n' + a + '\n\n' + b + '\n\n#### Article 2\n\nFin.\n')
    assert ('heading', a) in out and ('heading', b) in out


def test_open_chapter_wrapper():
    a = 'Chapitre IV\n\nChamp'
    b = 'Chapitre V\n\nPortée'
    body = '1. Le paragraphe est remplacé par ce qui suit :\n\n« Texte du paragraphe. »\n\n'
    out = rows(HEADER + '## Article 1\n\nDébut.\n\n### Article\n\n' + a + '\n\n' + body + b + '\n\n' + body)
    assert any(k == 'heading' and s.endswith(a) for k, s in out)
    assert ('heading', b) in out
    assert not any('Texte du paragraphe' in s for k, s in out if k == 'heading')
