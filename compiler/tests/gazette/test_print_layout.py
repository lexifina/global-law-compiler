"""Tightly set publication layouts, including wrapped captions."""
import pytest

from compiler.tests.gazette.test_absorption import FILED, LEAD, rows
from compiler.tests.gazette.test_jorf_boundaries import PAIR


@pytest.mark.parametrize('mast', [
    'Bundesgesetzblatt\n\nTeil I\n\n2023\n\nAusgegeben zu Bonn am 30. Januar 2023',
    'Bundesgesetzblatt\n\n2023\n\nTeil I\nAusgegeben zu Bonn am 19. Juni 2023',
    'Bundesgesetzblatt |\n\nTeil II\n\n1962 Ausgegeben zu Bonn am 23. März 1962 Nr. 6',
    'Bundesgesetzblatt\n\nTeil I\n\n1321\n\nZ1998 A\n\n1964\n\nAusgegeben zu Bonn am 16. Oktober 1964',
    'Bundesgesetzblatt\n\nZ1998A\n\nTeil I\n\n1273\n\n1969\n\nAusgegeben zu Bonn am 10. Juli (969',
])
def test_title_sheet_is_not_part_of_first_provision(mast):
    out = rows('# Gesetz\n\n## Wortlaut\n\n' + mast + '\n\nAusfertigung.\n')
    assert ('furniture', mast) in out
    assert any(t == 'Ausfertigung.' for _, t in out)


def test_mere_page_reference():
    out = rows('# Gesetz\n\nBekanntmachung im\nBundesgesetzblatt\nTeil II\n1969\nangezeigt.')
    assert not any(k == 'furniture' and 'Teil II' in t for k, t in out)


@pytest.mark.parametrize('head', ['Chương II\nQUY ĐỊNH CHUNG',
                                  'Mục 1\nPHƯƠNG PHÁP\nĐỊNH GIÁ ĐẤT',
                                  'Chương II\nĐỀ ÁN Đóng cửa mỏ khoáng sản,\nphương án đóng cửa mỏ khoáng sản'])
def test_congbao_compressed_caption(head):
    out = rows('# NGHỊ ĐỊNH\n## Điều 1. Phạm vi\nNội dung.\n' + head + '\n## Điều 2. Quy định\nNội dung.')
    assert ('heading', head) in out
    assert sum(k == 'provision' for k, t in out) == 2


def test_congbao_two_levels():
    out = rows('# NGHỊ ĐỊNH\n## Điều 1. Phạm vi\nNội dung.\nChương II\nQUY ĐỊNH CỤ THỂ\n'
               'Mục 1\nCÁC KHOẢN CHI\n## Điều 2. Quy định\nNội dung.')
    assert ('heading', 'Chương II\nQUY ĐỊNH CỤ THỂ') in out
    assert ('heading', 'Mục 1\nCÁC KHOẢN CHI') in out


def test_congbao_not_a_division():
    out = rows('# NGHỊ ĐỊNH\n## Điều 1. Phạm vi\nNội dung theo\nChương II\ncủa Luật này.\n'
               '## Điều 2. Quy định\nNội dung.')
    assert any(k == 'provision' and 'Chương II' in t for k, t in out)


@pytest.mark.parametrize('head', ['PART 21--[AMENDED]', 'PART 21--MEMBERSHIP OF THE FEDERAL\nRESERVE SYSTEM',
                                  'PART 21--ORDERS AND\nREGULATIONS', '## PART 21—ORDERS'])
def test_register_part_and_wrapped_instruction(head):
    amend = '1. The authority citation for part 21 continues\nto read as follows:\n    Authority: 10 USC 1.'
    sub = 'Subpart CC--Air Emissions\nand Containers'
    second = '2. Section 21.1 is amended by revising paragraph (a).'
    out = rows(LEAD + head + '\n\n    ' + amend + '\n\n' + sub + '\n\n    ' + second + '\n\n' + FILED)
    for k, text in [('heading', head), ('provision', amend), ('heading', sub), ('provision', second)]:
        assert (k, text) in out


@pytest.mark.parametrize('head', ['PART 21--REGULATIONS', '## PART 21—REGULATIONS'])
def test_register_confirmation(head):
    rule = 'Accordingly, the interim final rule amending part 21 is adopted as a final rule.'
    out = rows(LEAD + head + '\n\n' + rule + '\n\n' + FILED)
    assert ('heading', head) in out
    assert ('provision', rule) in out


def test_register_advertisement_and_contents():
    for tail in ['    1. The authority citation for part 21 continues to read as follows:',
                 'Subpart A--Orders\nSec.\n21.1 Purpose.\n21.2 Scope.\n' + FILED]:
        out = rows(LEAD + 'PART 21--ORDERS\n\n' + tail)
        assert not any(k == 'heading' and t.startswith('PART 21') for k, t in out)


def test_designation_echo():
    title = '第二章　通信和信息安全'
    first = '## 第一条\n\n第一条　总则。'
    second = '## 第二条\n第二条　通信和信息安全。'
    out = rows('# 法规\n\n第一章　总　　则\n\n' + first + '\n\n' + title + '\n\n' + second)
    assert ('heading', title) in out
    assert [t for k, t in out if k == 'provision'] == [first, second]


def test_no_echo_in_chapter_reference():
    text = '## 第一条\n\n第一条　总则。\n第二章　通信和信息安全。\n\n## 第二条\n第二条　通信。'
    assert not any(t.startswith('第二章') and k == 'heading' for k, t in rows('# 法规\n' + text))


@pytest.mark.parametrize('title', ['A C C O R D', 'T R A I T É', 'C O N V E N T I O N'])
def test_letterspaced_instrument(title):
    annex = '## Article\n\n' + title + '\nENTRE LES PARTIES\n\nArticle 1er\nTexte.\n\nArticle 2\nTexte.'
    assert ('annex', annex) in rows(PAIR + annex)


def test_instrument_with_nested_titles():
    t = ('## Article\n\nRégime de cotisation\n\n## TITRE Ier : FINANCEMENT\n\n### Article\n\n'
         'Article 1er\n\nTexte.\n\nArticle 2\n\nTexte.\n\n## TITRE II : DISPOSITIONS\n\n'
         '### Article\n\nArticle 3\n\nFin.')
    # The publisher wrapper still introduces one annex, but the titles
    # and numbered internal articles must not disappear inside a single leaf.
    # Verdict 88058cc2 (18 Dec): the articles are provisions of that annex, not annexes of their own.
    out = rows(PAIR + t)[len(rows(PAIR)):]
    assert out[0][0] == 'annex' and out[0][1].startswith('## Article\n\nRégime de cotisation')
    assert [s.split('\n')[0] for k, s in out if k == 'provision' and s.strip() != '### Article'] == [
        'Article 1er', 'Article 2', 'Article 3']
    assert not any(k == 'annex' and s.startswith('Article ') for k, s in out)
    assert sum(k == 'heading' and s.startswith('## TITRE') for k, s in out) == 2


def test_adjacent_sheet_unaccented_body():
    title = 'Bekanntmachung über den Geltungsbereich des Übereinkommens Nr. '
    header = ('# ' + title + '22\n\n- Fundstelle: BGBl. II\n\n## Text\n\n'
              'Text aus der Textschicht der PDF-Ausgabe, ungeprüft; zweispaltige Seiten erscheinen verschränkt.\n\n')
    def notice(num):
        return title.replace(' über', '\nüber').replace('Ü', 'U') + str(num) + '\nVom 1. Juni 2000\nInhalt.'
    out = rows(header + notice(11) + '\n' + notice(22))
    assert [s for k, s in out if k == 'provision'] == [notice(22)]
    assert any(k == 'note' and notice(11) in s for k, s in out)


def test_internal_title_not_independent():
    text = '## Article\n\nRemplacer :\n\n## TITRE Ier : FINANCEMENT\n\n### Article\n\nArticle 1er\n\nTexte.'
    assert not any(k == 'annex' for k, _ in rows(PAIR + text))


def test_removed_and_reserved_parts():
    heads = ['## PART 21—[Removed]', '## PART 22—[Removed]']
    out = rows(LEAD + heads[0] + '\n\n1. Part 21 is removed.\n\n' + heads[1] +
               '\n\n2. Reserved part 22 is removed.\n\n' + FILED)
    assert all(('heading', h) in out for h in heads)
    assert ('provision', '2. Reserved part 22 is removed.') in out


def test_peer_caption_and_rule():
    title = '## Final Regulations for the New Year'
    body = 'Pursuant to the Act, the following rules apply.'
    head = '## PART 23—[AMENDED]'
    out = rows(LEAD + head + '\n\n' + title + '\n\n' + body + '\n\n' + FILED)
    assert ('heading', head) in out and ('heading', title) in out
    assert ('provision', body) in out


@pytest.mark.parametrize('head', ['PART 21--RULES  [AMENDED]', 'Subpart C--Special Regulations--Areas'])
def test_register_gap(head):
    from compiler.frontends.gazette.adapter import subpart_tails, _chunk
    amend = '2. Section 21.3 is amended by revising paragraph (f) to read as'
    lines = ['Sec. 21.1 Text.', '', 'Authority: 10 USC 2.', '', head, '', amend, 'follows:', '', 'Sec. 21.3 Other.']
    chunks = [_chunk(['sec:21.1'], 0, 1), _chunk(['sec:21.3'], 9, 10)]
    out = subpart_tails(lines, chunks)
    assert any(c['a'] == 4 and c['b'] == 6 and c.get('head_role') for c in out)
    assert any(c['a'] == 6 and c['b'] == 9 and not c.get('head_role') for c in out)


def test_congbao_long_stacked_caption():
    title = 'Mục 1. ' + 'CÁC KHOẢN CHI; ' * 10 + 'GIÁ ĐẤT'
    out = rows('# NGHỊ ĐỊNH\n## Điều 1. Phạm vi\nNội dung.\n\nChương II\n\nQUY ĐỊNH CỤ THỂ\n\n'
               + title + '\n\n## Điều 2. Quy định\nNội dung.')
    assert ('heading', 'Chương II\n\nQUY ĐỊNH CỤ THỂ') in out
    assert ('heading', title) in out


@pytest.mark.parametrize('end,n', [('.', 3), (':', 2), (' như sau:', 2)])
def test_one_missing_heading_tag(end, n):
    out = rows('# NGHỊ ĐỊNH\n## Điều 7. Phạm vi\nNội dung' + end + '\nĐiều 8. Phương pháp\n'
               '1. Quy định.\n2. Quy định.\n\n## Điều 9. Quy định\nNội dung.')
    assert sum(k == 'provision' for k, t in out) == n


def test_chapter_after_table_rule():
    title = 'Chapitre V\n\nDispositions relatives au détachement'
    out = rows(PAIR + '=========\n\n' + title + '\n\n## Article\n\nArt. 3. - Fin.')
    assert ('heading', title) in out


def test_long_spanish_caption():
    caption = 'CAPÍTULO V Del Secretario de la Comisión ' + 'para el Desarrollo y ' * 6 + 'de\nlas Unidades'
    out = rows('# Reglamento\n\nARTÍCULO 1.- Contenido.\nARTÍCULO 2.- Texto.\n' + caption +
               '\nARTÍCULO 3.- Más texto.')
    assert ('heading', caption) in out


def test_combining_vowel_label():
    article = 'Điều 8. Phương pháp\n1. Quy định.\n2. Quy định.'
    out = rows('# NGHỊ ĐỊNH\n## Điều 7. Phạm vi\nNội dung.\n' + article + '\n\n## Điều 9. Quy định\nNội dung.')
    assert ('provision', article.replace('Điều', 'Điều')) in out


def test_sheet_straddles_first_chunk():
    from compiler.frontends.gazette.adapter import printed_lines, _chunk
    lines = ['Intro.', 'Bundesgesetzblatt', '', 'Teil II', '1961', '', 'Ausgegeben zu Bonn am 8. Juni 1961 Nr. 26',
             '', 'Tag Seite', '', 'Artikel 1']
    out = printed_lines(lines, [_chunk(['pre'], 0, 2), _chunk(['art:1'], 10, 11)])
    assert any(c['a'] == 1 and c['b'] == 7 and c['path'] == ['cont'] for c in out)


def test_jorf_repeated_chapter_prefix():
    cap = '### Chapitre 237 : -2 NAVIRES'
    out = rows(PAIR + '### Chapitre 237 - 2\n\n#### Article 237-2.13\n\nTexte.\n\n' + cap +
               '\n\n#### Article 237-3.01\n\nGénéralités.\n\n---\n\nFait à Paris.')
    assert ('heading', cap) in out
