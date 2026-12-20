"""Distinguish a schedule title from references both to and from it."""
from test_east import build, labels, of


def test_caption_delimiters_and_forms():
    ns, s = build('jp', '''第1条　例
別表　手数料（第２条、第５条関係）
別表１　形状、意匠
別表　第4条関係
附表
附録
別記様式
別記様式第２号
様式第７号の２
''')
    aa = of(ns, 'annex')
    assert labels(aa) == [('別表', ''), ('別表１', '1'), ('別表', ''), ('附表', ''),
                          ('附録', ''), ('別記様式', ''), ('別記様式第２号', '2'), ('様式第７号の２', '7_2')]
    assert [n['ext']['step'] for n in aa[-3:]] == ['form'] * 3


def test_wrapped_pointer_does_not_end_provision():
    ns, s = build('jp', '''第１条　次の
別表
で定める。
別表１
ア欄に掲げる区域。
別表第1
）に定める。
別表
中「甲」を「乙」とする。
別表 の左欄に掲げる文書
別表 に定める額
別表 左欄に掲げる学校
第２条　例。
''')
    assert not of(ns, 'annex')
    assert s['provisions'] == 2


def test_inline_table_then_articles_again():
    ns, s = build('jp', '''第３条の７　次のとおり。
別表第１
第４条　適用
別表第２
第７条　不適用
（対象）
第３条の８　別に定める。
第４条　本文。
附則別表１
事項
第２編　経過措置
第１章　通則
第９条　例。
''')
    assert [k for _, k in labels(of(ns, 'provision'))] == ['3_7', '3_8', '4', '9']
    assert len(of(ns, 'annex')) == 3


def test_forms_list_with_markdown_targets():
    ns, s = build('jp', '''第１条　例。
様式第８号
申請書
## 第１条
　第２条
## 第３条
様式第９号
報告書
## 第４条
''')
    assert labels(of(ns, 'provision')) == [('第１条', '1')]
    assert len(of(ns, 'annex')) == 2


def test_long_chapter_enumerating_benefits():
    caption = '　' + '介護給付費、特例介護給付費、' * 8 + '訓練等給付費の支給'
    ns, _ = build('jp', '## 第１条\n本文。\n第２章' + caption + '\n（支給申請）\n## 第２条\n例。\n'
                  + '第３章' + caption + 'に関する規定を準用する。\n')
    assert labels(of(ns, 'heading')) == [('第２章', '2')]
