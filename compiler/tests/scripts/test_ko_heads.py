"""Text boundaries in uncaptioned articles and numbered forms."""
from test_east import _one, G, build, labels, of


def test_plain_cabinet_stream():
    bundle, stats = _one(G['kr'], '2:kp-wipo-cabinet-secondary', '''제1장 일반규정
제1조 이 규정은 절차를 정한다.
제2조 기관, 기업소, 단체는 정해진 기간에 신청한다.
제3조 등록을 하려고 할 경우에는 신청서를 제출한다.
제1조 및 제2조에 따라 신청한다.
''')
    assert stats['provisions'] == 3
    assert labels(of(bundle.rows('node'), 'provision'))[-1] == ('제3조', '3')


def test_omitted_and_transferred_articles():
    ns, _ = build('kr', '''## 제1조
제2조의 3(절차) 신청한다.
제3조 제3조(목적) ① 생략
제4조 제4조 <삭제 2010. 1. 1.>
제5조 [제3조로 이동 2017. 1. 1.]
제6조 ① ~ ③ 생략
제7조 부터 제8조 까지 생략
제9조 및 제10조는 생략
''')
    assert [n for _, n in labels(of(ns, 'provision'))] == ['1', '2_3', '3', '4', '5', '6', '7', '9']


def test_command_with_repeated_target_and_replacement_text():
    ns, _ = build('kr', '''## 제1조(다른 조례의 개정)
## 제5조
제5조제1항제5호 및 제6호를 각각 삭제하고,
## 제7조의2
제7조의2   를 다음과 같이 신설한다.
제7조의2(새 조문) 본문.
''')
    assert labels(of(ns, 'provision')) == [('제1조', '1'), ('제7조의2', '7_2')]


def test_form_titles_with_delimiters():
    ns, _ = build('kr', '''## 제1조
별지 제1호서식의 제목을 다음과 같이 한다.
별지 제1호서식을 삭제하고, 별지 제2호서식을 별지와 같이 한다.
별지 제1호서식_지급 신청서
별지 제2호서식[제8조(지급)]
별지 제3호서식] 명세서
별지 제4호서식<삭제 2020.1.1>
_별지 제5호서식_확인서
별지 제6호서식(재산관리에서의 지원 신청서)
별지 제7호서식) 삭제
''')
    assert [n for _, n in labels(of(ns, 'annex'))] == list('1234567')


def test_numberless_amending_act_has_operative_paragraphs_not_articles_named_for_targets():
    ns, s = build('kr', '''규칙 일부를 다음과 같이 개정한다.
## 제1조
제1조 중 “갑”을 “을”로 한다.
## 제2조
제2조제1항 중 “갑”을 “을”로 한다.
## 부칙
이 규칙은 공포한 날부터 시행한다.
''')
    assert not s['provisions']
    cmds = [n for n in of(ns, 'paragraph') if n['ext'].get('reading') == 'amending_text']
    assert len(cmds) == 2
    assert all(n['label_source'] == 'counted' for n in cmds)


def test_captioned_article_in_sequence_with_editorial_formula_before_body():
    ns, _ = build('kr', '''## 제1조(목적)
제1조(목적) 본문.
## 제2조(위임)
제2조(위임) 를 다음과 같이 한다.
시장이 필요하다고 인정할 때에는 위임할 수 있다.
## 제3조(시행)
제3조(시행) 본문.
''')
    assert [n for _, n in labels(of(ns, 'provision'))] == ['1', '2', '3']
