"""Mixed Markdown/plain designation streams: a boundary and its reference twin."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_b1 import _one, checks  # noqa: E402

G = {'jp': 'ja-Jpan/1', 'kr': 'ko-Kore/1', 'cn': 'zh-Hans/1', 'tw': 'zh-Hant/1'}


def build(cc, text):
    bundle, stats = _one(G[cc], 'n:' + cc, text)
    res = checks.run_all(bundle)
    bad = {r['check']: r['examples'][:2] for r in (res[0] if isinstance(res, tuple) else res) if not r['ok']}
    assert not bad, bad
    return list(bundle.rows('node')), stats


def of(rows, kind):
    return [n for n in rows if n['kind'] == kind]


def labels(rows):
    return [(n.get('label_raw'), n['ext'].get('label')) for n in rows if n.get('label_source') == 'text']


def test_jp_numbered_supplement_and_tables():
    text = '''## 第1条
附則第二条の規定を適用する。
別表第2の規定を適用する。
附　則
（施行期日）
１　施行する。
（経過措置）
5　次のとおり。
一　例
別表第2の3（第9条関係）
第12条第1項\t第3条\t表
様式第１号（第２条関係）
例
附　則（平成28年3月28日条例第11号抄）
3　施行する。
'''
    ns, s = build('jp', text)
    assert labels(of(ns, 'paragraph')) == [('１', '1'), ('5', '5'), ('一', '1'), ('3', '3')]
    assert [n['ext']['step'] for n in of(ns, 'annex')] == ['sch', 'form']
    assert len([n for n in of(ns, 'heading') if n['ext'].get('step') == 'suppl']) == 2
    assert s['provisions'] == 1


def test_jp_scoped_article_addresses():
    ns, s = build('jp', '''# 例
第1条　本文
附則
第1条　施行
附　則（平成7年3月31日規則第8号）抄
第1条　適用
別表
第12条第1項\t第1条
第12条の規定による。
''')
    arts = of(ns, 'provision')
    assert len(arts) == s['provisions'] == 3
    assert len(set(n['ext']['label_key'] for n in arts)) == 3
    assert all('identity_pending' not in n['ext'] for n in arts)


def test_kr_block_ends_at_form():
    ns, s = build('kr', '''## 제1조(목적)
제1조(목적) 예.
제2조에 따른다.
별표 1에 따른다.
제2장 총 칙
## 제2조(적용)
제2조(적용) 예.
## 부 칙 <제31호, 2020. 4. 2.>
부 칙 <제31호, 2020. 4. 2.>
제 1 조 (시행일) 예.
제2조 내지 제4조 생략
부 칙 〈2004. 1. 1.〉
제1조 삭 제 <2023.3.13.>
[별지 제1호서식] 신청서
[별지 제8호서식]재심의신청서
별표
''')
    assert len(of(ns, 'carried')) == 2
    assert s['provisions'] == 2 and s['provisions_all'] == 5
    assert len(of(ns, 'annex')) == 3
    assert all(n['parent_key'] == ns[0]['node_key'] for n in of(ns, 'annex'))
    assert any(n['ext'].get('step') == 'chp' for n in of(ns, 'heading'))


def test_zh_chapters_and_display_repetition():
    ns, s = build('cn', '''# 例
目录
第一章 总则
第二章 例
第一章 总则
## 第一条
第一条  例。
第二章  例
## 第二条
第二条 例。
''')
    assert labels([n for n in of(ns, 'heading') if n['ext'].get('step') == 'chp']) == [('第一章', '1'), ('第二章', '2')]
    assert s['provisions'] == 2


def test_tw_points_before_table():
    ns, _ = build('tw', '''# 規定
一、目的。
二、適用：
（一）例
1.說明
2.說明
（二）例
三、例。
附表 
例
''')
    assert labels(of(ns, 'paragraph')) == [('一', '1'), ('二', '2'), ('三', '3')]
    assert len(of(ns, 'subparagraph')) == 2 and len(of(ns, 'point')) == 2
    assert len(of(ns, 'annex')) == 1


def test_ja_spelling_and_calendar_gloss():
    ns, _ = build('jp', '''## 第１条
付則第３条に定める。
付　則
１　例
附則(同年規則第2号)
例
附則(令和3年(2021年)3月31日規則第26号) 抄
２　例
別表第1(第3条関係)一覧
別表(第6条関係)使用料
別表第1(第3条関係)の規定による。
''')
    h = [n for n in of(ns, 'heading') if n['ext'].get('step') == 'suppl']
    assert len(h) == 3 and all(n['label_source'] == 'text' for n in h)
    assert len(of(ns, 'annex')) == 2


def test_ko_form_title_not_particle():
    ns, _ = build('kr', '''## 제1조
[별지 제4호서식]의 내용
별지 제1호서식에 따른다.
[별지 제4호서식]의견제출서
별지 제1호서식-기금지원신청서
''')
    assert len(of(ns, 'annex')) == 2


def test_ja_links_and_continuations_not_annexes():
    ns, s = build('jp', '''第１条　例
[様式第１号] [様式第２号]
（設置）
第２条　次の
別表
の掲げる施設。
[別表第１]
第３条　例
別表第1
第4条第1項　市長　区長
''')
    assert s['provisions'] == 3
    assert labels(of(ns, 'annex')) == [('別表第1', '1')]


def test_ja_toc_scope_and_amending_instructions():
    ns, s = build('jp', '''目次
前文
第１章　総則（第１条）
附則
例
第１章　総則
## 第１条
例
附則
１　次のように改める。
## 第７条
第７条を次のように改める。
## 第７条
第７条 削除
''')
    assert s['provisions'] == 2
    assert [x['ext']['label_key'] for x in of(ns, 'provision')] == ['art:1', 'suppl:#1/art:7']


def test_ko_abridged_form_of_supplement():
    ns, s = build('kr', '''## 제1조
칙(2020.8.2. 규칙 제1060호 개정)
## 제1조(시행일)
제1조(시행일) 예.
별지 제1호서식 중 “가”를 “나”로 한다.
''')
    assert s['carried'] == 1 and s['provisions'] == 1 and not of(ns, 'annex')


def test_ja_paragraphs_lists_and_supplement_domains():
    ns, _ = build('jp', '''第1条　用語
(1)　定義
(2)　定義
２　次のとおり。
- 一　公園
- 二　住宅
３　本文
100 円以上
附則
１　例
(1)　例
(2)　例
附則(令和2年条例第2号)
１　例
''')
    ps = of(ns, 'paragraph')
    assert labels(ps) == [('２', '2'), ('３', '3'), ('１', '1'), ('１', '1')]
    assert ps[-1]['parent_key'] != ps[-2]['parent_key']
    sub = of(ns, 'subparagraph')
    assert labels(sub) == [('1', '1'), ('2', '2'), ('一', '1'), ('二', '2'), ('1', '1'), ('2', '2')]
    assert sub[2]['parent_key'] == ps[0]['node_key']
    assert sub[4]['parent_key'] == ps[2]['node_key']


def test_ko_circled_and_list_levels_including_first_inline():
    ns, _ = build('kr', '''## 제1조(예)
제1조(예) ① 다음과 같다.
1. 가
2. 나
② 다음과 같다.
1. 가
2. 나
2024. 1. 1.
부칙
① 조문
② 본문
''')
    ps = of(ns, 'paragraph')
    assert labels(ps) == [('①', '1'), ('②', '2')] * 2
    sub = of(ns, 'subparagraph')
    assert labels(sub) == [('1', '1'), ('2', '2')] * 2
    assert [x['parent_key'] for x in sub] == [p['node_key'] for p in ps[:2] for _ in range(2)]


def test_zh_elide_numbered_display_twins_and_colon():
    ns, _ = build('cn', '''## 一、
一、甲
## 二、
二、乙
''')
    assert labels(of(ns, 'paragraph')) == [('一', '1'), ('二', '2')]
    _, s = build('cn', '''## 第一条：
甲
## 第二条：
乙
''')
    assert s['provisions'] == 2


def test_zh_printed_table_and_pointer():
    ns, _ = build('tw', '''第一條　見附表。
附表
所示項目。
第二條　例
附表
單位：元
類別
數額
一
1
''')
    assert len(of(ns, 'annex')) == 1
    assert len(of(ns, 'provision')) == 2


def test_jp_split_dates_and_insertions():
    ns, _ = build('jp', '''第1条　例
(4)　甲
(4)の2　乙
一の二　丙
附　則
（昭和46年10月１日条例第29号）
(1) 例
(2) 例
附　則
（昭和47年10月１日条例第29号）
１　例
一の二　例
別表(二)　表
様式第3(その2)
''')
    assert labels(of(ns, 'subparagraph')) == [('4', '4'), ('(4)の2', '4_2'), ('一の二', '1_2')]
    assert labels(of(ns, 'paragraph')) == [('1', '1'), ('2', '2'), ('１', '1'), ('一の二', '1_2')]
    assert labels(of(ns, 'annex')) == [('別表(二)', '2'), ('様式第3(その2)', '3_2')]
    assert labels(of(ns, 'division')) == [('附　則\n（昭和46年10月１日条例第29号）', 's46-29'),
                                          ('附　則\n（昭和47年10月１日条例第29号）', 's47-29')]


def test_jp_target_command_not_the_opening_words():
    ns, s = build('jp', '''## Art. 1 — 第１条
例
第２条     本文
改正前            改正後
第２条     例          第２条     例
第５条     （略）       第５条    （略）
## 第3条
第3条中央に置く。
## 第4条
第4条第3条第1項の者は、証を提出する。
## 第5条
第5条第1項中「甲」を「乙」に改める。
## 第6条
第6条を次のように改める。
''')
    assert [n['label_raw'] for n in of(ns, 'provision')] == ['第１条', '第２条', '第3条', '第4条']
    assert s['provisions'] == 4


def test_kr_insertions():
    ns, _ = build('kr', '''## 제1조
1. 가
1의2. 나
2. 다
''')
    assert labels(of(ns, 'subparagraph')) == [('1', '1'), ('1의2', '1_2'), ('2', '2')]


def test_kr_printed_tables_and_cross_references():
    ns, _ = build('kr', '''## 제1조(목적)
별표 중 “가”를 “나”로 한다.
별지 제1호서식 및 별지 제5호서식 중 “가”를 “나”로 한다.
서식1에 따른다.
별표 당진시 지원사업
서식1 신청서
서식2 동의서
별지 제1호서식~별지 제3호서식
별지 제1호서식 [제8조(이용)]
제2호서식 신청서
''')
    assert labels(of(ns, 'annex')) == [('별표', ''), ('서식1', '1'), ('서식2', '2'),
                                       ('별지 제1호서식~별지 제3호서식', '1_3'),
                                       ('별지 제1호서식', '1'), ('제2호서식', '2')]


def test_kr_uncaptioned_text_omissions_and_other_act_instruction():
    ns, s = build('kr', '''## 제1조(목적)
제2조 사업구역은 행정구역으로 한다.
제3조 제3조
삭제 <2020.2.14.>
제4조 〈삭제 2007.1.15.〉
## 부 칙 <2023. 12. 29. 규칙1294>
부 칙 <2023. 12. 29. 규칙1294>
제1조 이 규칙은 공포한 날부터 시행한다.
제2조 및 제3조 생략.
제4조 ~ 제6조 (생 략)
제7조 省略
## 제8조(다른 규칙의 개정)
제8조(다른 규칙의 개정) 다음과 같이 개정한다.
## 제8조(무료관람)
제8조(무료관람) 중 1. 예
제7조 중 “가”를 “나”로 한다.
''')
    assert labels(of(ns, 'carried')) == [('부 칙 <2023. 12. 29. 규칙1294>', '1294')]
    assert s['provisions'] == 4
    assert [v for _, v in labels(of(ns, 'provision'))] == ['1', '2', '3', '4', '1', '2', '4', '7', '8']


def test_cn_appendix_not_pointer_and_printed_final_division():
    ns, _ = build('cn', '''## 一、
目的
见附件。
## 二、
附则
本规定自公布日起施行。
附件1 费用标准
附件2：申请表
''')
    assert labels(of(ns, 'annex')) == [('附件1', '1'), ('附件2', '2')]
    assert len(of(ns, 'heading')) >= 1
    ns, _ = build('cn', '''第一条　例
附件1 规定的费用。
附件:《例》
附件:
## 第一条
例
''')
    assert len(of(ns, 'annex')) == 1
    assert len(of(ns, 'provision')) == 2


def test_zh_broken_lines_keep_designation_bytes():
    s = '第\xa0\n一\xa0 條'
    ns, st = build('tw', f'{s}　　本文。\n\n第\n十一\n條　次文。\n第\n十二條第一項所定。\n')
    assert st['provisions'] == 2
    assert labels(of(ns, 'provision')) == [(s, '1'), ('第\n十一\n條', '11')]


def test_compact_chapter_not_reference():
    for cc, first, second, article, ref in [
        ('jp', '第1章総則', '第2章普通税', '第1条', '第1章参照'),
        ('cn', '第一章总则', '第二章法律责任', '第一条', '第一章规定执行'),
    ]:
        ns, st = build(cc, f'{first}\n{article}　本文。\n{ref}\n{second}\n')
        assert [n['ext'].get('label') for n in of(ns, 'heading')] == ['1', '2']


def test_zh_other_point_separator():
    ns, _ = build('tw', '一. 甲。\n二．乙。\n三、丙。\n')
    assert labels(of(ns, 'paragraph')) == [('一', '1'), ('二', '2'), ('三', '3')]


def test_zh_article_inside_attachment_scope_and_points_before():
    ns, s = build('cn', '''## 一、
说明。
## 二、
附则
本规定自公布日起施行。
附件-1
第一章总则
## 第一条
第一条　例。
附件2
## 第一条
第一条　例。
''')
    assert s['provisions'] == 2
    assert labels(of(ns, 'paragraph')) == [('一', '1'), ('二', '2')]
    assert labels(of(ns, 'heading')) == [('第一章', '1')]
    ann = of(ns, 'annex')
    assert labels(ann) == [('附件-1', '1'), ('附件2', '2')]
    ps = of(ns, 'provision')
    assert [n['parent_key'] for n in ps] == [n['node_key'] for n in ann]
    assert [n['ext']['label_key'] for n in ps] == ['sch:1/art:1', 'sch:2/art:1']


def test_zh_evidence_table_excerpts_not_articles_and_inline_frame_returns():
    for cc, appendix in [('tw', '附表\n項次\n違反法條\n一\n第六條'),
                         ('cn', '附件2\n目录表\n序号\n设定依据\n第十三条 例。'),
                         ('cn', '附录:\n一、其他规定\n第十三条 例。')]:
        ns, s = build(cc, '## 第一条\n例。\n' + appendix + '\n')
        assert s['provisions'] == 1
        assert len(of(ns, 'annex')) == 1
    ns, s = build('tw', '第一條　例。\n附表：\n┌──┐\n│例│\n└──┘\n第 2 條　施行。\n')
    assert s['provisions'] == 2
    assert of(ns, 'provision')[-1]['parent_key'] == ns[0]['node_key']


def test_cn_contents_with_numbered_attachments_and_pointer_then_signed_text():
    ns, s = build('cn', '''目 录
第一章 总 则 1
第二章 程序 3
附件1 11
## 一、基本信息 14
第一章 总 则
## 第一条
本文。
第二章 程序
## 第二条
本文。
附件：附件标题
办公室
2014年1月1日
附件1
附件标题
## 一、
一、说明。
''')
    assert labels(of(ns, 'annex')) == [('附件1', '1')]
    assert labels(of(ns, 'paragraph')) == [('一', '1')]
    assert s['provisions'] == 2


def test_zh_article_list_levels_after_heading():
    ns, s = build('tw', '第一條　下列：\n一、例。\n（一）甲。\n1.乙。\n二、例。\n')
    assert s['provisions'] == 1
    assert labels(of(ns, 'paragraph')) == [('一', '1'), ('二', '2')]
    assert len(of(ns, 'subparagraph')) == len(of(ns, 'point')) == 1


def test_ko_date_and_caption_only_supplements_keep_printed_years():
    ns, s = build('kr', '''제1조(본문) 예
부 칙 [1995-4-28]
제1조(시행일) 이 규칙은 공포한 날부터 시행한다.
## 부 칙 <2014. 10. 29. 전부개정>
부 칙 <2014. 10. 29. 전부개정>
제1조(경과조치) 예
부 칙 〈개정 1997·02·20〉
예
부 칙 <'93. 5. 7.>
예
부 칙 < 8. 1. 25.>
예
부 칙 <2021. 12. 20. 규칙 제32 일괄개정>
예
부칙［2020. 6. 7. 조례 제40호］
예
부 칙 (조례 제41호, 2021. 1. 3.
예
부칙 (자치법규 일괄개정조례)
예
부칙 제1조 중 “가”를 “나”로 한다.
''')
    assert s['provisions'] == 1
    assert [v for _, v in labels(of(ns, 'carried'))] == [
        '1995-04-28', '2014-10-29', '1997-02-20', '93-05-07', '8-01-25', '32', '40', '41', '']
    assert [n['ext']['label_key'] for n in of(ns, 'provision')] == [
        'art:1', 'suppl:1995-04-28/art:1', 'suppl:2014-10-29/art:1']


def test_ko_bracketed_form_ranges_titles_and_branch():
    ns, _ = build('kr', '''## 제3조
[별지 제1호서식]에서 [별지 제3호서식]까지 개정한다.
[별지 제1호서식 ~ 별지 제4호서식]
[별지 제2호서식~제5호서식] 증명서
[별지 제3호서식(갑)] (앞쪽)
[별지 제4호의2서식]
[별표1 ~ 5]
''')
    assert [v for _, v in labels(of(ns, 'annex'))] == ['1_4', '2_5', '3_갑', '4_2', '1_5']


def test_cn_solid_division_parenthetical():
    ns, _ = build('cn', '''## 第十条
第十条 例
第三章各部门(单位)职责
## 第十一条
第十一条 例
第三章(单位)规定
''')
    assert [v for _, v in labels(of(ns, 'heading'))] == ['3']


def test_ja_supplement_with_omission_and_no_era():
    ns, _ = build('jp', '''第１条　例
附則(昭和41年7月4日条例第7号)　(条文省略)
附 則（平成15年3月31日規則第5号） 略
附則（抄）
この条例は、公布の日から施行する。
附　則（千葉県規則第78号）
１　この規則は、令和８年４月１日から施行する。
附則(令和2年4月1日条例第3号)に定める。
''')
    assert len([h for h in of(ns, 'heading') if h['ext'].get('step') == 'suppl']) == 4
    assert [v for _, v in labels(of(ns, 'division'))] == ['s41-7', 'h15-5', '', '78']


def test_ko_mixed_supplement_punctuation_and_wrapped_date():
    ns, _ = build('kr', '''제1조(본문) 예
부 칙 2006.8.8.
① 예
부 칙 .<2014. 10. 29. 전문개정>
① 예
부 칙 조례 제2801호 제정>
예
부 칙 <2011.
3. 2.>
예
부 칙 <2011. 3. 2.>에 따른다.
부 칙 2021. 1. 5. 규칙 제32호 제1조를 삭제한다.
부칙 제1조(예)에 따른다.
''')
    assert [v for _, v in labels(of(ns, 'carried'))] == ['2006-08-08', '2014-10-29', '2801', '2011-03-02']


def test_ko_forms_with_inner_titles_and_serials():
    ns, _ = build('kr', '''제1조(본문) 예
[별지 제1호서식]에서 [별지 제3호서식]까지 개정한다.
[별지 제1호서식 주차권]
[별지 제2호서식 납입서]
[별지 제3호서식〕 신청서
[별지 제4호서식~제5호]
[별표 6 ~ 별표 7]
[별표 8 및 별표 9의2]
[별지 제10호서식(갑)]을 신설한다.
[별지 제11호서식 신청서]에 따른다.
''')
    assert [v for _, v in labels(of(ns, 'annex'))] == ['1', '2', '3', '4_5', '6_7', '8_9_2']


def test_ja_supplement_compound_and_reference_lines():
    ns, _ = build('jp', '''第１条　例
附則(令和2年条例第17号)の規則で定める日は、令和5年5月7日とする。
附 則（昭和28年４月１日条例第16号）から
附 則（平成８年６月24日条例第７号）まで 略
附則(／昭和37年6月1日条例第13号／昭和38年2月1日条例第2号／)
この条例は、公布の日から施行する。
附　則(平成23年9月30日条例第42号(題名改正))
(施行期日)
１　例
附 則 (平 成 一 〇 年 規 則 第 二 七 号 )抄
例
附    則（条例の一部を改正する条例
               （平成 29 年条例第２３号））抄
例
附則(令和3年9月16日条例第52号、''' + '関係条例及び' * 20 + '''条例の一部を改正する条例第1条による改正)
例
附則(令和4年規則第1号)から
第２条の規定を適用する。
''')
    assert [v for _, v in labels(of(ns, 'division'))] == [
        's28-16_h8-7', 's37-13_s38-2', 'h23-42', 'h10-27', 'h29-23', 'r3-52']


def test_ja_supplement_preserves_era_including_first_year():
    ns, _ = build('jp', '''第１条　例
附則(令和元年条例第9号)
例
附則（平成元年規則第5号）
例
附則(昭和30年3月19日)　略
附則(平11年条例第32号)抄
例
附則(昭23年4月1日規則第12号)
例
附則(同年条例第14号)
例
''')
    assert [v for _, v in labels(of(ns, 'division'))] == [
        'r1-9', 'h1-5', '昭和30年3月19日', 'h11-32', 's23-12', '同年条例第14号']


def test_ko_supplement_address_ends_before_attached_text():
    ns, _ = build('kr', '''제1조(본문) 예
## 부 칙 (2013. 3. 8. 조례 제1308호) 의왕시 보육사업에 관한 조례
제1조(시행일) 예
## 부 칙 <제839호, 2009. 4. 28.>제1조(시행일) 이 조례는 공포한 날부터 시행한다.
## 부 칙 <제1059, 2013. 12. 12.>제1조(시행일) 이 조례는 공포한 날부터 시행한다.
## 부 칙 <2015. 1. 27. 규칙 1065> 제1항 부터 제25항 까지는 생략한다.
부 칙 <제1099호, 2009. 4. 28.>에 따른다.
부 칙 <제1100호, 2009. 4. 28.> 제1조 중 “가”를 “나”로 한다.
부 칙 <2013-12-1> 제1조를 삭제한다.
''')
    assert labels(of(ns, 'carried')) == [
        ('부 칙 (2013. 3. 8. 조례 제1308호)', '1308'), ('부 칙 <제839호, 2009. 4. 28.>', '839'),
        ('부 칙 <제1059, 2013. 12. 12.>', '1059'), ('부 칙 <2015. 1. 27. 규칙 1065>', '1065')]


def test_ko_subforms_and_number_lists():
    ns, _ = build('kr', '''제1조(본문) 예
별표 1 및 별표 2를 삭제한다.
[별지 제1호서식(갑)]을 신설한다.
[별지 제1호서식]에서 제2조까지 개정한다.
[별지 제1호서식(을)] 증명서
[별지 제2호서식의3] 공고
[별지 제3호서식 부표1]
[서식4의2] 공고
별표1, 2, 3
별표 4, 별표 5
별지 제1, 2, 3, 4호 서식
별지제1호서식부터 별지제5호서식까지
[별지 제7호서식]에서 [별지 제8호서식]까지
''')
    assert [v for _, v in labels(of(ns, 'annex'))] == [
        '1_을', '2_3', '3_부표1', '4_2', '1_2_3', '4_5', '1_2_3_4', '1_5', '7_8']


def test_ko_chapter_separator_and_deletion_vs_directive():
    ns, _ = build('kr', '''제1장· 국내ㆍ외 교류 협력 증진
제1조(목적) 예
제2장ㆍ보칙
제2조(절차) 예
제3장<삭제 2024.8.14.>
제4장<장 번호 및 제목 삭제 2020.3.30.>
제5장(제23조부터 제30조까지)을 삭제한다.
제6장<삭제>를 삭제한다.
''')
    assert [v for _, v in labels(of(ns, 'heading'))] == ['1', '2', '3', '4']


def test_ja_solid_chapters_and_sections_vs_reference_and_contents():
    ns, _ = build('jp', '''目次
第1章総則(第1条)
第2章委員長及び委員等
第1節人員に関する基準(第2条)
第1章総則
第1条　例
第2章委員長及び委員等
第1節人員に関する基準
第2条　例
第4章自立訓練(機能訓練)
第5章就労継続支援A型
第9章通所リハビリテーション
第10章都市緑地法に基づく緑地の保全のための制限
第11章中第２６条を第２３条とし、
第12章第３節を削る。
第13章運営に関する基準(第172条)
第14章の規定により
''')
    assert [v for _, v in labels(of(ns, 'heading'))] == ['1', '2', '1', '4', '5', '9', '10']


def test_ja_toc_restarts_subordinate_numbers_within_chapters():
    ns, _ = build('jp', '''目次
第1章総則(第1条)
第2章訪問介護
第1節基本方針(第2条)
第2節人員に関する基準(第3条)
第3章通所介護
第1節基本方針(第4条)
第2節設備に関する基準(第5条)
第4章通所リハビリテーション
附則
第1章総則
第1条　例
附則（令和元年郡山市条例第39号）
第1条　例
''')
    assert labels(of(ns, 'heading')) == [('第1章', '1'), ('附則（令和元年郡山市条例第39号）', 'r1-39')]
    assert [x['ext']['label_key'] for x in of(ns, 'provision')] == ['art:1', 'suppl:r1-39/art:1']


def test_ko_enclosed_title_and_attached_serial():
    ns, _ = build('kr', '''제1조(목적) 예
## 부 칙 (2007. 3. 5. 조례(개정) 제267호)
예
## 부 칙 (부안군 행정기구 설치 조례 시행규칙) < 7. 1. 5. 규칙937>
예
## 부 칙 (대전광역시 기금관리 조례)<제687호,
예
부 칙 (조례)<2007.01 .5.조례 1809>에 따른다.
부 칙 (조례) <2017. 5. 26.>
예
''')
    assert [v for _, v in labels(of(ns, 'carried'))] == ['267', '937', '687', '2017-05-26']


def test_ko_titled_schedules_vs_commands_and_dated_deletions():
    ns, _ = build('kr', '''제1장<삭 제> 2015.10.29.
제2장 <삭제> 2024.12.23.
제3장<삭제>를 삭제한다.
제1조(목적) 예
별표 1, 별지 제2호서식을 다음과 같이 개정한다.
[별표 3]의 내용 중 “갑”을 “을”로 한다.
[별지 제1호서식] 과 [별지 제3호서식]을 삭제한다.
별표1~2, 별지 제1호서식
별표 제1호서식~제3호서식
별표 4(제1종 전용주거지역에서 건축할 수 있는 건축물)
별표 5 - 준공업지역 안에서 건축할 수 없는 건축물
[별표 6 음식물류 폐기물 배출요령]
[별지 제3호서식] 의 견 제 출 서
[별지 제4호서식] 과 태 료 납 부 독 촉 장
''')
    assert [v for _, v in labels(of(ns, 'heading'))] == ['1', '2']
    assert [v for _, v in labels(of(ns, 'annex'))] == ['1_2_form_1', '1_3', '4', '5', '6', '3', '4']


def test_ja_ordinal_before_form_and_displayed_parts():
    ns, s = build('jp', '''第1条　例
別記第１号様式（第２条関係）
[画像]
第２号様式(第3条関係)
[画像]
第三号の二様式(第四条関係)申込書
第４号様式の３（第１条関係）
第5号様式　その1(第40条関係)
第5号様式(その２)(第40条関係)
様式第6号その2(第1条関係)
別記第七号様式甲(第三十五条関係)
別記第七号様式乙(第三十五条関係)
第8号様式削除
第９号様式　申請書(第1条)
（経過措置）
第2条　例
''')
    assert labels(of(ns, 'annex')) == [
        ('別記第１号様式', '1'), ('第２号様式', '2'), ('第三号の二様式', '3_2'),
        ('第４号様式の３', '4_3'), ('第5号様式　その1', '5_1'), ('第5号様式(その２)', '5_2'),
        ('様式第6号その2', '6_2'), ('別記第七号様式甲', '7_甲'), ('別記第七号様式乙', '7_乙'),
        ('第8号様式', '8'), ('第９号様式', '9')]
    assert {n['ext']['step'] for n in of(ns, 'annex')} == {'form'}
    assert s['provisions'] == 2


def test_ja_ordered_forms_in_prose_do_not_end_the_article():
    ns, s = build('jp', '''第1条　例
別記第３号様式中「印」を削る。
第２号様式によるものとする。
第３号様式
の例により、作成する。
第４号様式　を次のように改める。
第５号様式から第７号様式までを削る。
第８号様式(第５条関係)中「甲」を「乙」に改める。
第９号様式（第２条関係）の規定を適用する。
第10号様式その1の項を削る。
第11号様式の2に規定する。
第12号様式　中「甲」を
''')
    assert of(ns, 'annex') == []
    assert s['provisions'] == 1


def test_ko_table_and_form_as_one_unnumbered_caption():
    ns, _ = build('kr', '''제1조(목적) 예
별표 및 별지서식
별표 및 별지
별표 및 별지 제1호서식~제5호서식
별표 및 별지(조례)
별표1 및 별표2의제목중 “면”을 “동”으로 한다
''')
    assert [n['label_raw'] for n in of(ns, 'annex')] == [
        '별표 및 별지서식', '별표 및 별지', '별표 및 별지 제1호서식~제5호서식', '별표 및 별지']


def test_ja_fields_division_article_and_ordinal_tail():
    ns, _ = build('jp', '''目次
第 １ 章 総則 (第 1 条)
第 ２ 章 規制 (第 2 条～第 9 条)
附 則
第 １ 章 総則
（目的）
## 第 1 条
第 1 条 この条例は、次の事項を定める。
第 ２ 章 規制
第 1 節 大気の保全に関する措置
（定義）
## 第 84 条
第 84 条 この節において次の例による。
第 84 条 の ２　この条例の規定を適用する。
第 84 条 の規定による。
第 84 条の２を削る。
第 85 条 第１項中「甲」を「乙」に改める。
第 1 条に規定する事項
''')
    assert labels(of(ns, 'heading')) == [('第 １ 章', '1'), ('第 ２ 章', '2'), ('第 1 節', '1')]
    assert labels(of(ns, 'provision')) == [('第 1 条', '1'), ('第 84 条', '84'), ('第 84 条 の ２', '84_2')]


def test_ja_own_line_field_delimiter_not_a_table_or_page():
    ns, _ = build('jp', '''第1条　届出書については、次のとおりとする。
2　
条例第2条第2項の報告書は、別に定める。
３　

法第12条の規定による。
4 年次休暇の単位は、一日とする。
５    年金たる損害補償を受ける権利を有する者は、
6
本文
7 年
8　　　
9\t　\t　\t
10 円
附則
１　
この条例は、公布の日から施行する。
''')
    assert labels(of(ns, 'paragraph')) == [('2', '2'), ('３', '3'), ('4', '4'), ('５', '5'), ('１', '1')]


def test_ja_numbered_form_component_with_title():
    ns, _ = build('jp', '''第1条　例
様式第57号　その1の2
[画像]
様式第26号　その2［現年度用］
[画像]
様式第41号　その1〔標識〕
[画像]
様式第41号　その2の項を削る。
''')
    assert labels(of(ns, 'annex')) == [('様式第57号　その1の2', '57_1_2'), ('様式第26号　その2', '26_2'),
                                        ('様式第41号　その1', '41_1')]


def test_ja_spacing_roundtrip():
    from compiler.frontends.scripts import labels as grammar
    raw = '第 １ 条 の 二 から 第 ４ 条 ノ 三まで'
    assert grammar.roundtrip_ok(G['jp'], raw, '1_2..4_3')
    assert grammar.parse(G['jp'], raw + '　削除').raw == raw


def test_ja_spaced_reference_or_amending_command():
    ns, _ = build('jp', '''第 １ 条　目的は次のとおり。
第 ７ 条の ２ の 次 に次 の １ 条を 加 え る 。
第 34条 第 1項 第 3号 に 規 定 す る 条件
第８ 条の１ ２第 １号 ア 中「例」を「例示」に改める。
第４ 条 及び第５条中「例」を「例示」に改める。
第 17 条 第 12 条の規定にかかわらず、次のとおり。
''')
    assert labels(of(ns, 'provision')) == [('第 １ 条', '1'), ('第 17 条', '17')]


def test_ja_exhibit_contract_restarts_with_own_title():
    ns, _ = build('jp', '''第1条　この規則は、次のとおりとする。
附則
この規則は公布の日から施行する。
別記1(第2条関係)
建設工事請負契約入札参加資格
(趣旨)
第1条　令の規定による。
第2条　次の要件を満たすものとする。
第5号様式
建設工事請負契約約款
(総則)
## 第1条
発注者及び受注者は、次の事項を守る。
附則(令和2年規則第14号)
(施行期日)
第1条　この規則は公布の日から施行する。
''')
    ann = of(ns, 'annex')
    ps = of(ns, 'provision')
    assert [p['parent_key'] for p in ps[1:4]] == [ann[i]['node_key'] for i in (0, 0, 1)]
    assert [p['ext']['label_key'] for p in ps[:4]] == ['art:1', 'sch:1/art:1', 'sch:1/art:2', 'form:5/art:1']
    assert ps[4]['ext']['label_key'].startswith('suppl:')


def test_ja_form_list_display_references_not_article_text():
    ns, _ = build('jp', '''第1条　様式は、別記のとおりとする。
別記
様式一覧表
主な関係条文
摘要
1
歳入歳出予算見積書
## 第10条
○
2
継続費見積書
## 第10条
省令の様式に準ずる。
3
繰越計算書
## 第50条
第75条において準用する第50条第１項。
（補則）
## 第2条
この規則に定めるもののほか、別に定める。
''')
    assert labels(of(ns, 'provision')) == [('第1条', '1'), ('第2条', '2')]
    assert of(ns, 'provision')[1]['ext']['label_key'] == 'art:2'


def test_ja_supplement_form_replacement_preserves_scope():
    ns, _ = build('jp', '''第1条　略
第3条　略
附則(令和2年規則第14号)
第2条　別記第72号様式を次のように改める。
第72号様式　削除
(経過規定)
第3条　この規則施行の際、従前の例による。
''')
    ps = of(ns, 'provision')
    assert ps[2]['ext']['label_key'].startswith('suppl:')
    assert ps[3]['parent_key'] == ps[2]['parent_key']
    assert ps[3]['ext']['label_key'] == ps[2]['ext']['label_key'][:-1] + '3'


def test_ja_form_subparts_before_or_after_article_reference():
    ns, _ = build('jp', '''第1条　略
第20号様式（甲）（第90条関係）
第20号様式（乙）（第90条関係）
第3号様式(第11条関係)(その3)
第3号様式(第11条関係)その5
第3号様式(第11条関係)その5の項を削る。
第7号様式(第22条関係)
''')
    assert labels(of(ns, 'annex')) == [('第20号様式（甲）', '20_甲'), ('第20号様式（乙）', '20_乙'),
                                       ('第3号様式(第11条関係)(その3)', '3_3'), ('第3号様式(第11条関係)その5', '3_5'),
                                       ('第7号様式', '7')]


def test_ja_display_repeats_pdf_wrap_or_start_of_deleted_range():
    ns, _ = build('jp', '''(目的)
## 第 25 条
第 25 条 この規則は届出について定める。
## 第 26 条
第 26 条 前条の規定による届出をした者は、当該届出に係る

## 第 25 条
第 25 条第 1 項第 1 号に掲げる事項があるときは届け出る。
## 第 27 条
第 27 条から第 29 条まで 削除
(申請)
## 第 30 条
第 30 条 第 22 条の規定による。
''')
    assert labels(of(ns, 'provision')) == [('第 25 条', '25'), ('第 26 条', '26'),
                                            ('第 27 条から第 29 条まで', '27..29'), ('第 30 条', '30')]


def test_ko_authority_column_is_not_a_sequence_of_articles():
    ns, s = build('kr', '''제1조(목적) 이 조례는 예이다.
[별표]
위임 사무                근거
가. 사무                같은 법률 제60조,
## 제60조의3
제60조의3
나. 다른 사무
## 제8조
제8조
## 부 칙
## 제1조
제1조(시행일) 이 조례는 공포한 날부터 시행한다.
''')
    assert s['provisions'] == 1
    assert len(of(ns, 'annex')) == 1
    assert len(of(ns, 'carried')) >= 1


def test_ko_amending_targets_and_quoted_continuation_are_not_new_articles():
    ns, s = build('kr', '''## 제1조
제1조 중 “법 제1조”를 “법
## 제3조
제3조 및 제8조, 「법」 제3조에 따라”로 한다.
제3조의2를 다음과 같이 신설한다.
## 제3조의2
제3조의2(지원) ① 예산으로 지원한다.
## 제4조
제4조 제목 외의 부분을 제1항으로 하고, 같은 조에 제2항을 신설한다.
## 제5조
제5조(감독) 시장은 확인한다.
## 제6조
제6조 및 제7조 삭제
''')
    assert [v for _, v in labels(of(ns, 'provision'))] == ['3_2', '5', '6']
    assert s['provisions'] == 3


def test_ko_angle_table_caption_vs_reference():
    ns, _ = build('kr', '''제1조(목적) 예
<별표 1> <개정 2023.4.27.> <전문개정>
위임사무
<별표 3> <전문개정>
요율
<별표 1>을 다음과 같이 한다.
<별표 5>에 따른다.
''')
    assert labels(of(ns, 'annex')) == [('별표 1', '1'), ('별표 3', '3')]


def test_ja_contents_are_entries_not_a_single_instrument_title():
    text = '''# 条例
目　次
前文
第１章 総則（第１条）
第２章 雑則（第２条）
附　則
第１章 総則
第１条　例
第２章 雑則
第２条　例
附　則
本文
'''
    ns, _ = build('jp', text)
    raw = text.encode()

    def spans(reading):
        return [raw[s:e].decode().strip() for n in ns if n['ext'].get('reading') == reading
                for _, s, e, _ in n['segments']]

    assert spans('title_block') == ['# 条例']
    assert spans('contents_entry') == ['前文', '第１章 総則（第１条）', '第２章 雑則（第２条）', '附　則']
    assert [n['ext']['label_key'] for n in of(ns, 'provision')] == ['art:1', 'art:2']
    assert [v for _, v in labels(of(ns, 'heading'))][:2] == ['1', '2']


def test_ja_contents_mix_articles_with_chapters():
    ns, _ = build('jp', '''目次
第1章　会議
第1節　総則
第1条(参集)
第2条　（欠席の届出）
第2節　議案
第3条(議案)
附則
第1章　会議
第1節　総則
(参集)
第1条　委員は、参集する。
''')
    assert len([n for n in ns if n['ext'].get('reading') == 'contents_entry']) == 7
    assert labels(of(ns, 'heading')) == [('第1章', '1'), ('第1節', '1')]
    assert labels(of(ns, 'provision')) == [('第1条', '1')]


def test_zh_prose_returns_to_article_after_enumeration():
    for num in ('（一）', '（5）', '一、'):
        text = ('## 第一条\n\n第一条 例：\n\n' + num + '甲。\n\n本条所列各项适用。\n\n'
                '其他规定如下：\n\n（二）乙。\n')
        ns, _ = build('cn', text)
        art, = of(ns, 'provision')
        ps = [n for n in of(ns, 'paragraph') if n['label_source'] == 'counted']
        assert [n['segments'][0][1] for n in ps] == [text.encode().index(t.encode()) for t in ('本条', '其他')]
        assert all(p['parent_key'] == art['node_key'] for p in ps)
        assert of(ns, 'subparagraph')[-1]['parent_key'] == ps[-1]['node_key']


def test_zh_display_is_first_line_of_its_own_item_at_each_depth():
    for head in ('## 一、\n\n一、例：', '## 第一条\n\n例：'):
        text = head + '\n\n## （一）\n\n（一）甲；\n\n## （二）\n\n（二）乙：\n## 1.\n1.例。\n'
        ns, _ = build('cn', text)
        first, second = of(ns, 'subparagraph')
        point, = of(ns, 'point')
        for n, m in [(first, '（一）'), (second, '（二）'), (point, '1.')]:
            assert n['segments'][0][1] == text.encode().index(('## ' + m).encode())
        assert point['parent_key'] == second['node_key']
        assert first['segments'][0][2] <= second['segments'][0][1]


def test_zh_continuations_and_closing_text_within_point():
    text = '一、例：\n（一）持有\n\n甲；\n\n以及乙。\n\n另有規定。\n二、例。\n'
    ns, _ = build('tw', text)
    assert len(of(ns, 'paragraph')) == 2
    item, tail = of(ns, 'subparagraph')
    assert tail['parent_key'] == item['parent_key']
    assert tail['segments'][0][1] == text.encode().index('另有'.encode())


def test_tw_single_newline_wrap_and_return_to_article():
    text = '第 1 條\n如下：\n一、例。\n二、乙\n    丙。\n前項各款所列情形，均得適用。\n本府應公告。\n'
    ns, _ = build('tw', text)
    ps = of(ns, 'paragraph')
    assert [x['segments'][0][1] for x in ps] == [text.encode().index(t.encode()) for t in ('一、', '二、', '前項', '本府')]
    assert len({p['parent_key'] for p in ps}) == 1


def test_zh_number_field_space_before_unit_with_flush_body():
    for cc, unit in [('cn', '条'), ('tw', '條')]:
        text = ('第三十三条 例。\n第三十四　条有下列情形之一的，可以不予受理：\n（一）甲。\n'
                '第三十五条 本条规定如下：\n第三十六　条规定的例外不适用。\n第三十六条 例。\n').replace('条', unit)
        ns, _ = build(cc, text)
        assert labels(of(ns, 'provision')) == [('第三十三' + unit, '33'), ('第三十四　' + unit, '34'),
                                                ('第三十五' + unit, '35'), ('第三十六' + unit, '36')]


def test_zh_private_field_separator_after_article():
    ns, _ = build('tw', '第一條\uf8f8 為施行本法。\n第二條 例。\n')
    assert labels(of(ns, 'provision')) == [('第一條', '1'), ('第二條', '2')]


def test_ja_adjacent_deleted_pair_is_one_printed_range():
    ns, _ = build('jp', '''第 4 章 削除
## 第 105 条
第 105 条及び第 106 条 削除
第 5 章 雑則
## 第 107 条
第 107 条 次に定める。
## 第 108 条
第 108 条から第 110 条まで 削除
第111条及び第112条　削除
第 113 条及び第 114 条の規定を適用する。
''')
    assert labels(of(ns, 'provision')) == [('第 105 条及び第 106 条', '105..106'), ('第 107 条', '107'),
                                            ('第 108 条から第 110 条まで', '108..110'), ('第111条及び第112条', '111..112')]
    assert of(ns, 'provision')[0]['segments'][0][1] == len('第 4 章 削除\n'.encode())


def test_ko_amendments_below_printed_paragraphs():
    text = '''## 부칙
제1조(법령의 개정) ① 이 조례 일부를 다음과 같이 개정한다.
제13조 중 “갑”을 “을”로 한다.
제14조제1항 중 “갑”을 “을”로 한다.
별지 제10호서식부터 별지 제12호서식까지를 각각 삭제한다.
② 이 규칙 일부를 다음과 같이 개정한다.
부칙 제2조제12항 중 “갑”을 “을”로 한다.
제5장 제목 중 “갑”을 “을”로 한다.
별표 중 “갑”을 “을”로 한다.
③ 제1조에 따라 시행한다.
제3조 및 제8조에 따른다.
별표 제1호에 따라 결정한다.
'''
    ns, _ = build('kr', text)
    p = of(ns, 'paragraph')
    assert labels(p) == [('①', '1'), ('②', '2'), ('③', '3')]
    sub = of(ns, 'subparagraph')
    assert [s['parent_key'] for s in sub] == [r['node_key'] for r in p[:2] for _ in range(3)]
    assert all(r['label_source'] == 'counted' and r['ext']['reading'] == 'amending_text' for r in sub)
    assert not of(ns, 'annex') and len(of(ns, 'provision')) == 1


def test_ko_repeated_target_headings_and_inner_item_formula():
    ns, _ = build('kr', '''## 제7조
제7조(다른 조례의 개정) 다음과 같이 개정한다.
1. 이 조례 일부를 다음과 같이 개정한다.
## 제25조
제25조 중 “갑”을 “을”로 한다.
## 제25조
제25조제1항 중 “갑”을 “을”로 한다.
## 제8조
제8조(시행) 시행한다.
''')
    assert labels(of(ns, 'provision')) == [('제7조', '7'), ('제8조', '8')]
    target = of(ns, 'subparagraph')[0]
    ops = [r for r in ns if r.get('parent_key') == target['node_key']]
    assert [r['kind'] for r in ops] == ['heading', 'point'] * 2
    assert all(not r.get('label_raw') for r in ops)


def test_ko_numberless_commands_resume_after_replacement_text():
    ns, s = build('kr', '''조례 일부를 다
음과 같이 개정한다.
제1조를 다음과 같이 한다.
## 제1조
제1조(목적) 이 조례는 사항을 정한다.
## 제2조
제2조제1항 중 “갑”을 “을”로 한다.
## 제2조
제2조제2항 중 “을”을 “병”으로 한다.
## 부칙
제1조(시행) 시행한다.
제2조(다른 규칙의 개정) 다음과 같이 개정한다.
제8조 중 “갑”을 “을”로 한다.
''')
    assert s['provisions'] == 1
    root, = of(ns, 'instrument')
    cmds = [r for r in ns if r.get('ext', {}).get('reading') == 'amending_text']
    assert [r['parent_key'] for r in cmds] == [root['node_key']] * 3 + [of(ns, 'provision')[-1]['node_key']]
    assert len([r for r in of(ns, 'heading') if r['ext'].get('reading') == 'amending_target']) == 2


def test_ko_bracketed_deletion_notes_are_still_articles():
    ns, _ = build('kr', '''제3조(신청) ② 신청한다.
제4조 [본조 삭제 2017.02.28]
제5조 [삭제 2019.4.26.]
제6조(권한) 이름을 쓴다.
제7조 [삭제 사유]에 따른다.
''')
    assert labels(of(ns, 'provision')) == [('제' + str(i) + '조', str(i)) for i in range(3, 7)]


def test_ko_target_list_and_form_substitutions_not_references():
    ns, _ = build('kr', '''## 부칙
제1조(다른 조례의 개정) ⑬ 이 조례 일부를 다음과 같이 개정한다.
별지 제2호서식의 “과장”을 “소장”으로 한다.
별지 제3호를 별지 4와 같이 한다.
제12조 “과장”을 “소장”으로 한다.
제57조의2 및 제57조의3은 삭제한다.
제7장 자치법규집 편찬 및 간행(제26조부터 제29조까지)를 삭제한다.
⑭ 이 조례에 따라 신청한다.
별지 제1호 서식의 증명서를 발급한다.
제9조 “표준”은 다음과 같다.
제8조를 제4조에 따라 적용한다.
제3조의 “과장”을 말한다.
''')
    p = of(ns, 'paragraph')
    ops = [r for r in ns if r['ext'].get('reading') == 'amending_text']
    assert len(ops) == 5 and {r['parent_key'] for r in ops} == {p[0]['node_key']}
    assert len(of(ns, 'provision')) == 1
    assert not of(ns, 'annex')


def test_ko_joint_omission_vs_change_with_wrapped_formula():
    ns, s = build('kr', '''규칙 일부를 다음과 같이 개
정한다.
## 제1조
제1조 및 제2조를 각각 다음과 같이 한다.
## 제1조
제1조(목적) 이 조례는 사항을 정한다.
## 제19조
제19조(종전의 제15조)의 제목 “(신청)”을 “(신청서)”로 한다.
## 부칙
제1조(시행일) 이 조례는 공포한 날부터 시행한다.
제2조 및 제3조(다른 조례의 개정) (생략)
''')
    assert s['provisions'] == 1
    assert labels(of(ns, 'provision'))[-1] == ('제2조 및 제3조', '2..3')
    ops = [r for r in ns if r['ext'].get('reading') == 'amending_text']
    assert len(ops) == 2 and {r['parent_key'] for r in ops} == {of(ns, 'instrument')[0]['node_key']}


def test_ko_repeated_form_serial_list():
    ns, _ = build('kr', '## 부칙\n이 조례는 공포한 날부터 시행한다.\n별지 제1호,2호서식\n')
    assert labels(of(ns, 'annex')) == [('별지 제1호,2호서식', '1_2')]


def test_ko_displayed_renumbering_before_first_article():
    ns, s = build('kr', '''## 제19조
제19조(종전의 제15조)의 제목 “(신청)”을 “(신청서)”로 한다.
## 부칙
제1조(시행일) 이 조례는 공포한 날부터 시행한다.
제19조(종전의 제15조)의 제목 “(신청)”을 “(신청서)”로 한다.
''')
    assert not s['provisions']
    assert labels(of(ns, 'provision')) == [('제1조', '1')]
    assert len([r for r in ns if r['ext'].get('reading') == 'amending_text']) == 2
