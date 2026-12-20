"""A reference in the held line stream is not a new designation."""
import pytest
from compiler.frontends.scripts import b1
from test_east import build, of


@pytest.mark.parametrize('join,tail', [('又は', 'に定めるもののほか、'),
                                      ('、', '及び'), ('及び', 'の規定は、')])
def test_broken_jp_reference(join, tail):
    ns, _ = build('jp', f'第６条\n給与条例第７条\n{join}\n第８条\n{tail}職員について準用する。\n'
                        '第７条\n給与について。')
    assert [x['label_raw'] for x in of(ns, 'provision')] == ['第６条', '第７条']


def test_jp_transfer():
    ns, _ = build('jp', '第１条　条例を改める。\n## 第八条\nを第九条とし︑第七条を第八条とする︒\n'
                        '## 第２条\n次の通り。')
    assert [x['label_raw'] for x in of(ns, 'provision')] == ['第１条', '第２条']


def test_jp_reference_column():
    ns, _ = build('jp', '## 第2条\n次の表のとおりとする。\n様式番号\n名称\n条例条項\n1\n申込書\n'
                        '## 第5条\n2\n預り書\n## 第9条\n(入居資格)\n## 第3条\n本文。')
    assert [x['label_raw'] for x in of(ns, 'provision')] == ['第2条', '第3条']


def test_jp_schedule_pointer():
    ns, _ = build('jp', '第２条　次の\n別表\n第３項第２号カの手数料の金額欄中「一」とあるのは、「二」とする。\n'
                        '別表\n第３項関係\n金額')
    assert len(of(ns, 'annex')) == 1


def test_division_body_is_not_article_caption():
    a = '## Глава 1.\nГлава 1. Общие положения\n'
    m = b1.read_marks('ru-Cyrl/1', (a + '## Статья 1.\nСтатья 1.\n').encode())
    assert m[-1][0] == len(a.encode())


def test_greek_law_reference():
    m = b1.read_marks('el-Grek/1', '## Άρθρο 2\n(κατά το\n## άρθρο 3 του Ν.1080/80)\n'.encode())
    assert len(m) == 1 and m[0][2].raw.endswith('2')


@pytest.mark.parametrize('prefix', ['01.а.', '01.в.', '4.2.I'])
def test_mixed_label(prefix):
    assert b1._item_label(prefix + ' Назва') == prefix
    assert b1._item_label('2.Не') == '2.'


def test_sequential_ladder_or_date():
    lines = ['3.2.8. Начало', '3.2.9. Текст', '3.2.10.Текст', '3.2.11. Текст',
             '3.2.13. Текст', '03.08.2004 Дата', '3.2.14. Текст']
    assert [v for _, v in b1._items('\n'.join(lines).encode())] == ['3.2.8.', '3.2.9.', '3.2.10.', '3.2.11.']
    assert b1._items('3.2.9. Текст\n3.2.10. Текст'.encode()) == []


def test_amending_instructions_are_not_a_title():
    a = '規則第４６号\n規則の一部を改正する規則\n'
    ns, _ = build('jp', a + '規則の一部を次のように改正する。\n第３条の見出し中「法」を「条例」に改める。\n'
                        '第７条を削り、次の１条を加える。\n（手続）\n第８条　本文。')
    assert len(of(ns, 'paragraph')) >= 3
    assert len(of(ns, 'heading')) == 1


def test_chapter_in_split_reference():
    ns, _ = build('jp', '第４条\n同条例第２章\n及び\n第３章\nの規定は、適用しない。\n'
                        '２　例外を定める。\n第３章\n手続\n第５条\n次の通り。')
    assert len([x for x in of(ns, 'heading') if x.get('label_raw') == '第３章']) == 1
    assert '２' in [x.get('label_raw') for x in of(ns, 'paragraph')]


def test_table_referred_to_by_numbered_row():
    ns, _ = build('jp', '第３条　本文。\n別表\n第３項第２号クの手数料は、当分の間、０円とする。\n'
                        '別表\n第３項第２号関係\n金額')
    assert len(of(ns, 'annex')) == 1


@pytest.mark.parametrize('cc,toc', [('cn', '目  录'), ('tw', '目錄')])
def test_caption_repeated_without_number_after_contents(cc, toc):
    intro = toc + '\n第一章 总则\n第二章 其他\n'
    art = '## 第一条\n  适用本办法。\n'
    second = ' 其他\n## 第二条\n  生效。'
    ns, _ = build(cc, intro + ' 总则\n' + art + second)
    starts = {x['segments'][0][1] for x in of(ns, 'heading')}
    assert {len(intro.encode()), len((intro + ' 总则\n' + art).encode())} <= starts
    # An absent heading must not be manufactured from its entry.
    ns, _ = build(cc, intro + ' 其他文字\n' + art)
    assert len(intro.encode()) not in {x['segments'][0][1] for x in of(ns, 'heading')}


def test_adjacent_copy_does_not_interrupt_sequence():
    def seq(nums):
        data = ''.join(f'## 11.10.{n}.\n\n11.10.{n}. Текст\n' for n in nums).encode()
        return [(a, s) for a, s in b1._items(data) if data[a:a+2] == b'##']
    assert [s for _, s in seq(range(8, 12))] == [f'11.10.{n}.' for n in range(8, 12)]
    assert [s for _, s in seq([8, 9, 11])] == ['11.10.8.', '11.10.9.']
    wrong = '3.2.8. Текст\n3.2.9. Текст\n## 3.2.10.\n3.2.11. Текст'
    assert [s for _, s in b1._items(wrong.encode())] == ['3.2.8.', '3.2.9.']


@pytest.mark.parametrize('inner', ['## 1)\n1) группа\n## 2)\n2) группа',
                                   '## 1) группа\n## 2) группа',
                                   '## 5.3.8.1. Подпункт', '1. Перечень\n2. Дополнение',
                                   'по закону от\n27.07.2010 года', 'текст ' * 620])
def test_sequence_across_children(inner):
    text = f'## 5.3.8.\n5.3.8. Акт\n{inner}\n' + ''.join(
        f'## 5.3.{i}.\n5.3.{i}. Пункт\n' for i in (9, 10, 11))
    labels = [(a, lab) for a, lab in b1._items(text.encode()) if lab.startswith('5.3.')]
    for n in (8, 9, 10, 11):
        assert (text.encode().index(f'## 5.3.{n}.'.encode()), f'5.3.{n}.') in labels
    assert len(labels) == 4 + ('5.3.8.1.' in inner)


@pytest.mark.parametrize('separator', ['## Закон', '## 6.2.1. Раздел', '5.3.15. Акт', '## 01.10.2020'])
def test_sequence_stops_before_new_subject(separator):
    text = f'5.3.8. Акт\n5.3.9. Акт\n{separator}\n5.3.10. Дата'
    assert '5.3.10.' not in dict(b1._items(text.encode())).values()
