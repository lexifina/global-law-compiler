"""Divisions with material between the title and the next numbered article."""
import pytest
from .test_ordinals import read


ID = ('BAB I\nUMUM\n\n## Pasal 1\n\nKetentuan.\nBAB II\nPENGAWASAN\nBagian Kesatu\n'
      'Pembinaan\n\n{rows}\n\n## Pasal 2\n\nmelakukan pembinaan.\n(2) Aturan.\n'
      'Bagian Kedua\nTata Cara\n\n## Pasal 3\n\nAkhir.')


@pytest.mark.parametrize('rows,expected', [
    ('(1)\n\n(2)\n\n(3)', '(1)\n\n(2)\n\n(3)'),
    ('(1) Pemerintah Daerah\npengurusan.\n\njdih.example.go.id', '(1) Pemerintah Daerah\npengurusan.'),
])
def test_columns_do_not_become_heading_or_preceding_pasal(rows, expected):
    data = read('l:id-sample', ID.format(rows=rows))
    assert [s for k, _, s in data if k == 'unparsed'] == [expected]
    assert [s for k, _, s in data if k == 'heading'][-3:] == [
        'BAB II\nPENGAWASAN', 'Bagian Kesatu\nPembinaan', 'Bagian Kedua\nTata Cara']
    assert [l for k, l, _ in data if k == 'provision'] == ['Pasal 1', 'Pasal 2', 'Pasal 3']
    if 'jdih' in rows:
        assert any(k == 'furniture' and s == 'jdih.example.go.id' for k, _, s in data)


@pytest.mark.parametrize('rows', ['(2)\n(1)', '(1) berlaku.', '(1)\n(3)'])
def test_do_not_infer_columns_from_arbitrary_paragraphs(rows):
    data = read('l:id-sample', ID.format(rows=rows))
    assert not any(k == 'unparsed' for k, _, _ in data)


NL = ('## Artikel 1 Gebied\n\nDe regels gelden hier.\n\nHoofdstuk 2 Algemene regels\n\n'
      'De algemene regels zijn van overeenkomstige toepassing op het plan.\n\n'
      '## Artikel 2 Overgangsrecht\n\nTekst.')


def test_chapter_before_unnumbered_rule_then_a_marked_article():
    data = read('l:nl-sample', NL)
    assert ('heading', 'Hoofdstuk 2', 'Hoofdstuk 2 Algemene regels') in data
    assert [(l, s.splitlines()[0]) for k, l, s in data if k == 'provision'] == [
        ('Artikel 1', '## Artikel 1 Gebied'),
        (None, 'De algemene regels zijn van overeenkomstige toepassing op het plan.'),
        ('Artikel 2', '## Artikel 2 Overgangsrecht')]


def test_inline_reference_does_not_open_chapter():
    data = read('l:nl-sample', NL.replace('Hoofdstuk 2 Algemene regels', 'Hoofdstuk 2 geldt ook.'))
    assert not any(k == 'heading' for k, _, _ in data)


def test_wrapped_chapter_title_and_following_article_have_the_same_chapter():
    from compiler.frontends.landact.adapter import layout
    text = ID.format(rows='').replace('PENGAWASAN', 'PENGAWASAN,\nDAN PEDOMAN')
    _, _, _, chunks, _ = layout(text + '\n\n## Pasal 4\n\nAturan.', 'id')
    assert [c['context'] for c in chunks if c['path'][0] in ('art:2', 'art:3', 'art:4')] == [
        ['chap:ii', 'sect-group:kesatu'], ['chap:ii', 'sect-group:kedua'], ['chap:ii', 'sect-group:kedua']]


def test_no_inheritance_past_unresolved_chapter():
    from compiler.frontends.landact.adapter import layout
    text = ID.format(rows='').replace('Bagian Kedua', 'BAB III\nCARA\nBagian Kedua\nParagraf 1')
    _, _, _, chunks, _ = layout(text, 'id')
    assert 'chap:ii' not in chunks[-1]['context']


def test_display_within_quoted_text_not_promoted():
    from compiler.frontends.landact.leads import divisions
    lines = NL.replace('De regels', '“De regels').splitlines()
    end = lines.index('## Artikel 2 Overgangsrecht')
    items = [dict(a=0, b=end, path=['art:1'], context=[]),
             dict(a=end, b=len(lines), path=['art:2'], context=[])]
    assert len(divisions(lines, items, 'nl')) == 2
    assert items[0]['b'] == end and not items[1]['context']
