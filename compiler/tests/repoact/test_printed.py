"""A printed local section/article number wins over inferred position."""
import pytest
from .test_shared_boundaries import _nodes


@pytest.mark.parametrize('unit,title,body,sec', [
    ('s:us-in', 'IC 16-36-7-15', 'Sec. 15.', '15'),
    ('s:us-nj', 'N.J.S. 19:8-2', '19:8-2.', '19:8-2'),
    ('s:us-mt', '2.59.1757', '2.59.1757', '2.59.1757'),
])
def test_repeated_section(unit, title, body, sec):
    rows, _ = _nodes(f'# {title}. Duty\n\n{body} The office shall publish.\n', unit)
    assert [(n['kind'], n['label_source'], n.get('label_raw')) for n, _ in rows] == [
        ('heading', 'text', title), ('provision', 'text', body)]
    assert rows[1][0]['ext']['provision_candidate']['path'] == ['sec:' + sec]


@pytest.mark.parametrize('unit,title,first', [
    ('s:us-dc', 'D.C. Code § 28:9-603', '- (a) The parties may agree.'),
    ('s:us-in', 'IC 16-36-7-15', 'Sec. 16. The authority shall publish.'),
    ('s:us-nj', 'N.J.S. 19:8-2', '19:8-20. The authority shall publish.'),
    ('s:us-mt', '2.59.1757', '2.59.1757.2 Test.'),
])
def test_heading_is_not_subsection(unit, title, first):
    rows, _ = _nodes(f'# {title}. Duty\n\n{first}\n', unit)
    title_node, body = (r for r, _ in rows)
    assert title_node.get('label_raw') == title
    assert body['label_source'] == 'counted' and not body.get('label_raw')


@pytest.mark.parametrize('mark', ['Madde\n1', 'MADDE\n  1', 'Madde    1'])
def test_actual_wrap_not_later_citation(mark):
    rows, _ = _nodes(f'Bakanlığından:\nKapsam\n{mark} — Metin MADDE 1 metin.\n'
                     'Kayıt\nMadde\n2 — Son.', '2:tr-gazette', lang='tr')
    assert [r.get('label_raw') for r, _ in rows if r['kind'] == 'provision'] == [mark, 'Madde\n2']


def test_czech_literal_ocr_label():
    rows, _ = _nodes('Úvod\n: čil. 1 Uvodní ustanovení\nči. 2 Poplatník\nčl. 3 Ohlašovací povinnost\n',
                     'l:cz', lang='cs')
    assert [r.get('label_raw') for r, _ in rows if r['kind'] == 'provision'] == ['čil. 1', 'či. 2', 'čl. 3']


@pytest.mark.parametrize('unit', ['s:in-mh', 's:pk-ba'])
def test_repeal_sections_after_formula(unit):
    text = ('It is hereby enacted:\n\n'
            '       1. This Ordinance may be called the Test Ordinance.\n'
            '2.      The enactments specified are repealed.\n'
            'Saving.      [3. The repeal shall not affect rights.\n')
    rows, _ = _nodes(text, unit)
    assert [r.get('label_raw') for r, _ in rows if r['kind'] == 'provision'] == ['1.', '2.', '3.']


@pytest.mark.parametrize('unit,title,expected', [
    ('s:us-ca', '# California Water Code § 21124', '§ 21124'),
    ('s:us-ut', '# Utah Code § 53G-7-1106. Procedures', '§ 53G-7-1106'),
    ('l:us-ca-local', '# 4.47.093 Suspension', '4.47.093'),
    ('l:us-il-local', '# 7-16-100 Permit', '7-16-100'),
    ('s:us-ct', '# 20-141-11', '20-141-11'),
    ('n:fi', '270/2021 Laki', '270/2021'),
    ('s:us-ca', '# 2022 Supplement to Water Code § 1', None),
    ('s:us-in', '# IC 16-36-7-15.8. Repealed', 'IC 16-36-7-15.8'),
])
def test_section_title(unit, title, expected):
    rows, _ = _nodes(f'{title}\n\nThe office shall publish.\n', unit)
    heading = rows[0][0]
    assert heading['kind'] == 'heading'
    assert heading.get('label_raw') == expected


@pytest.mark.parametrize('number', ['1', '2', '45'])
def test_session_section_and_code_title(number):
    printed = number + r'\.'
    rows, _ = _nodes('# N.J.S. 52:27BBB-44. Procedure\n\n' + printed + ' a. The board shall meet.', 's:us-nj')
    assert [r.get('label_raw') for r, _ in rows] == ['N.J.S. 52:27BBB-44', printed]
    assert rows[1][0]['ext']['path'] == ['sec:' + number]
