"""Cases where order in the file would give wrong labels or levels."""
from test_east import build, labels, of


def test_switch_from_implicit_subparagraph_list_to_numbered_paragraphs():
    ns, _ = build('jp', '''第１条　例
２の３　例
（１）文
附則
(1) 本文
(3) 本文
（経過措置）
３　例
（２）　乙
４　本文
''')
    ps = of(ns, 'paragraph')
    assert labels(ps) == [('２の３', '2_3'), ('1', '1'), ('3', '3'), ('３', '3'), ('４', '4')]
    sub = of(ns, 'subparagraph')
    assert labels(sub) == [('１', '1'), ('２', '2')]
    assert sub[1]['parent_key'] == ps[-2]['node_key']


def test_japanese_separate_label_line_and_decimal_stop():
    ns, _ = build('jp', '''第2条　定義
(1)　
例
(2)　
第1条を除く。
第３条　例
1. 甲
2. 乙
3.14 メートル
''')
    assert labels(of(ns, 'subparagraph')) == [('1', '1'), ('2', '2')] * 2


def test_korean_parenthesized_and_dates():
    ns, _ = build('kr', '''## 제3조(다른 조례의 개정)
제3조(다른 조례의 개정) (1) 생략
(2) 본문
(3) ~ (9) 생략
제4조(예)
1. 본문
2. 1996. 1. 1. 이후
2021. 4. 1.
3. 2. 1. 공포
''')
    assert labels(of(ns, 'paragraph')) == [('1', '1'), ('2', '2'), ('3', '3')]
    assert labels(of(ns, 'subparagraph')) == [('1', '1'), ('2', '2')]
