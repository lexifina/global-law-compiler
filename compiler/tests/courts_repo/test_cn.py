"""Synthetic Gazette and guiding reports, in the two held SPC layouts."""
import importlib
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
sys.path[:0] = [ROOT, os.path.join(ROOT, 'compiler/tests'), os.path.join(ROOT, 'compiler/frontends')]
from courts2 import run as CR
from courts_repo import b1 as B, countscan, run as R
from glcv.checks import run_all

R.install()
G = 'cn-repo-spc-gazette'
Z = 'cn-repo-spc-guiding'
GAZETTE = '''---
doc_type: "民事判决书"
decided: "2000-10-11"
source: "https://example.invalid/dataset"
original: "https://example.invalid/court"
---

# 案件

最高人民法院 民事判决书（摘要）

（ 2000 ）民 字第 1 号

上诉人：甲。

上诉人甲不服判决。

本院认为，依照规定，判决如下：

一、驳回上诉。

二、维持原判。

审 判 长 乙

二〇〇〇年十月十一日
'''
GUIDING = '''---
issued: "2010-09-08"
status: "不再参照"
withdrawn: "2019-01-01"
withdrawn_by: "通知（法〔2018〕1号）"
withdrawn_source: "https://example.invalid/notice"
source: "https://example.invalid/case"
---

指导性案例1号

甲诉乙

合同纠纷案

（讨论通过，发布）

关键词 民事

裁判要点

（一）裁判规则。

相关法条

《法》第一条

基本案情

二〇〇〇年订立合同。

裁判结果

一、停止。

裁判理由

（二）理由。

(生效裁判审判人员：丙)
'''


def build(c, t):
    r = B.front_matter(t.encode())
    key = '2000/1' if c == G else '最高人民法院/1'
    r.update(decision_id=key, court_id=c, _path=R.COURTS[c]['folder'] + '/' + key + '.md', _text=t)
    return CR.build_shard(c, [r], 'run-courts-repo-test')


def test_held_layouts():
    for c, t in ((G, GAZETTE), (Z, GUIDING)):
        b, st = build(c, t)
        res, _ = run_all(b)
        bad = [x['check'] for x in res if not x['ok']]
        assert not bad, bad
        assert st[0]['valid'] and st[0]['replay'] and not list(b.rows('party'))
        assert [n['node_key'] for n in b.rows('node')] == [n['node_key'] for n in build(c, t)[0].rows('node')]
        a, = b.rows('acquisition')
        assert a['licence'] and a['terms_ref']['sha256'] == R.CN_LICENSE_SHA
        assert a['retrieved_from'] == 'https://example.invalid/' + ('court' if c == G else 'case')


def test_gazette_sections():
    b, _ = build(G, GAZETTE)
    d, = b.rows('decision')
    assert d['held_form'] == 'summary' and d['decision_date'] == '2000-10-11'
    assert d['decision_type'] == 'judgment' and d['ext']['source'] == 'https://example.invalid/dataset'
    ns = list(b.rows('node'))
    assert [n.get('label_raw') for n in ns if n.get('label_raw')] == ['一、', '二、']
    assert [n['kind'] for n in ns if n['kind'] in ('heading', 'signature')] == ['heading'] * 2 + ['signature'] * 2
    p = {n['node_key']: n['kind'] for n in ns}
    assert [p[n['parent_key']] for n in ns if n['kind'] == 'paragraph'] == ['facts', 'reasoning'] + ['operative_part'] * 2
    d, = build(G, GAZETTE.replace('（摘要）', ''))[0].rows('decision')
    assert d['held_form'] == 'full_text'


def test_guidance_status_and_own_labels():
    b, _ = build(Z, GUIDING)
    d, = b.rows('decision')
    assert not d.get('decision_date') and d['ext']['issued'] == '2010-09-08' and d['held_form'] == 'summary'
    x = d['ext']['guidance_tombstone']
    assert x['subject'] == d['expression'] and x['by'] == '法〔2018〕1号' and x['on'] == '2019-01-01'
    assert x['text_retained'] and x['tombstone_id']
    ns = list(b.rows('node'))
    assert [n.get('label_raw') for n in ns if n.get('label_raw')] == ['（一）', '一、', '（二）']
    assert sum(n['kind'] == 'heading' for n in ns) == 9 and ns[-1]['kind'] == 'signature'
    active = '\n'.join(s for s in GUIDING.replace('不再参照', '有效').splitlines() if not s.startswith('withdrawn'))
    d, = build(Z, active)[0].rows('decision')
    assert 'guidance_tombstone' not in d['ext']


def test_cn_counts_and_scope():
    assert countscan.classify('协议共九条。'.encode())['cls'] == 'unknown'
    assert countscan.classify('本判决书共五段。'.encode())['cls'] == 'declared'
    from courts_repo import b1_cn
    b1_cn.configure('/nonexistent.git')
    try:
        assert B.decision_id('案例/最高人民法院公报/2000/1.md') == (G, '2000/1')
        assert B.decision_id('案例/指导性案例/最高人民法院/1.md') == (Z, '最高人民法院/1')
        for path in ('案例/指导性案例/其他/1.md', '案例/典型案例/1.md', '司法解释/1.md'):
            assert B.decision_id(path) is None
    finally:
        importlib.reload(B)


def test_cn_inline_orders_and_lists():
    for c, t in ((G, GAZETTE), (Z, GUIDING)):
        changed = t.replace('上诉人甲不服判决。', '证据：1.证据；2.证据（见附件）。数值为1.2或2.3。')
        changed = changed.replace('判决如下：\n\n一、驳回上诉。\n\n二、', '判决如下： 一、驳回上诉；二、')
        if c == Z:
            changed = changed.replace('基本案情\n', '基本案情\n\n事实：（一）事项一。（二）事项二。\n')
        b, st = build(c, changed)
        assert st[0]['valid'] and st[0]['replay']
        ns = list(b.rows('node'))
        raw = [n.get('label_raw') for n in ns if n.get('label_raw')]
        if c == G:
            assert raw == ['1.', '2.', '一、', '二、'], raw
            p = {n['node_key']: n['kind'] for n in ns}
            assert [p[n['parent_key']] for n in ns if n.get('label_raw')] == ['facts']*2 + ['operative_part']*2
        else:
            assert len(raw) == 5, raw


def test_cn_final_order_and_not_a_list():
    changed = GAZETTE.replace('一、驳回上诉。\n\n二、维持原判。', '维持原判。').replace('如下：\n\n', '如下：')
    changed = changed.replace('上诉人甲不服判决。', '参见：（一）项、（二）项。（一）款。')
    b, st = build(G, changed)
    assert st[0]['valid'] and st[0]['replay']
    ns = list(b.rows('node'))
    assert not [n for n in ns if n.get('label_raw')]
    p = {n['node_key']: n['kind'] for n in ns}
    assert [p[n['parent_key']] for n in ns if n['kind'] == 'paragraph'] == ['facts', 'reasoning', 'operative_part']


def test_cn_issue_reasons_and_keywords():
    for prefix in ('关于本案问题。本院认为：', '对于以上争议焦点，本院认为：'):
        b, _ = build(G, GAZETTE.replace('本院认为，', prefix))
        assert any(n['kind'] == 'reasoning' for n in b.rows('node'))
    for kw in ('关键词：民事', '关键词民事', '关键词　民事'):
        b, st = build(Z, GUIDING.replace('关键词 民事', kw))
        assert st[0]['replay'] and st[0]['valid']
        ns = list(b.rows('node'))
        j = [i for i, n in enumerate(ns) if n['kind'] == 'heading'][3]
        assert ns[j+1]['kind'] == 'note' and ns[j+2]['kind'] == 'heading'


def test_docket_sample_retains_only_owned_rows():
    from glcv.bundle import Bundle
    # Table 21 is keyed by decision, not node. Include the boundary and two joined rows.
    trees = [dict(tree_id=str(100 + i)) for i in range(41)]
    decisions = [dict(decision_id='court/' + t['tree_id'], **t) for t in trees]
    dockets = [dict(decision=d['decision_id'], role='lead') for d in decisions]
    dockets += [dict(decision=dockets[-2]['decision'], role='joined') for _ in range(2)]
    b = Bundle(tables=dict(tree=trees, decision=decisions, docket=dockets))
    view = B.fault_view(b)
    assert len(view.rows('docket')) == 42
    assert view.rows('docket') == dockets[:40] + dockets[41:]
    assert len(b.rows('docket')) == 43
    assert len(view.rows('tree')) == 40
    assert len(view.rows('decision')) == 40


def test_docket_sample_never_masks_foreign_owner():
    from glcv.bundle import Bundle
    b = Bundle(tables=dict(tree=[dict(tree_id='t')], decision=[dict(tree_id='t', decision_id='c/1')],
                           docket=[dict(decision='c/2', role='lead')]))
    try:
        B.fault_view(b)
    except ValueError as exc:
        assert 'docket' in str(exc)
    else:
        raise AssertionError('docket without owner must fail')


def test_cn_quoted_sibling_boundaries():
    for end in ('。”', '”', '】', ']', '。\ue008', '」', '』'):
        for a, c in [('（二）', '（三）'), ('1.', '2.'), ('三、', '（四）')]:
            t = '陈述：' + a + '内容' + end + c + '内容。维持第一、二、三项。'
            b, st = build(G, GAZETTE.replace('上诉人甲不服判决。', t))
            assert st[0]['valid'] and st[0]['replay']
            assert [n['label_raw'] for n in b.rows('node') if n.get('label_raw')] == [a, c, '一、', '二、'], (end, a, c)


def test_cn_tail_runs_preserve_each_role_and_date():
    tail = '代 理 审 判 员　甲二〇〇〇年十月十一日书 记 员 乙'
    for space in ['　', '']:
        t = GAZETTE.split('审 判 长')[0] + '审 判 长 甲' + space + tail
        b, st = build(G, t)
        assert st[0]['valid'] and st[0]['replay']
        ns = [n for n in b.rows('node') if n['kind'] == 'signature']
        assert len(ns) == 4
        assert [t.encode()[a:z].decode() for n in ns for _, a, z, _ in n['segments']] == [
            '审 判 长 甲', '代 理 审 判 员　甲', '二〇〇〇年十月十一日', '书 记 员 乙']


def test_cn_intermediate_signed_order_in_one_report():
    t = GAZETTE + '\n书 记 员 乙\n\n最高人民法院民事裁定书\n\n（2010）民一号\n\n另案。\n\n审 判 长 甲\n'
    b, st = build(G, t)
    assert st[0]['valid'] and st[0]['replay']
    kinds = {s: n['kind'] for n in b.rows('node') for _, s, e, _ in n['segments']}
    assert [kinds[t.encode().index(x.encode())] for x in ('审 判 长 乙', '二〇〇〇', '书 记', '最高人民法院民事', '审 判 长 甲')] == [
        'signature', 'signature', 'signature', 'heading', 'signature']


def test_cn_dot_glyphs_inside_sequence():
    for t, expected in [
        ('理由：1\ue010甲；2\ue010乙；3.丙。', ['1\ue010', '2\ue010', '3.']),
        ('会议：1“.甲。2.乙。', ['1“.', '2.']),
        ('费用：1\ue01005元；2\ue01030元。', []),
        ('不含：1\ue010甲。', []),
    ]:
        b, st = build(G, GAZETTE.replace('上诉人甲不服判决。', t))
        assert st[0]['valid'] and st[0]['replay']
        assert [n['label_raw'] for n in b.rows('node') if n.get('label_raw')] == expected + ['一、', '二、']


def test_cn_joint_instances_not_item_one():
    for t, expected in [
        ('一、二审法院查明：事实。\n\n一、二审法院认为：理由。', []),
        ('一、二审案件受理费由甲负担。', []),
        ('理由：（一）维持。一、二审费用由甲负担。（二）驳回。', ['（一）', '（二）']),
        ('理由：一、一、二审法院。 一、二审法院查明。二、意见。', ['一、', '二、']),
        ('理由：一、二审法院查明。二、意见。', ['一、', '二、']),
        ('理由：一、二审判决认定。\n\n二、意见。', ['一、', '二、']),
        ('理由：一、甲。二、乙。三、丙。三、丁。四、戊。', ['一、', '二、', '三、', '三、', '四、']),
    ]:
        b, st = build(G, GAZETTE.replace('上诉人甲不服判决。', t))
        assert st[0]['valid'] and st[0]['replay']
        assert [n['label_raw'] for n in b.rows('node') if n.get('label_raw')] == expected + ['一、', '二、'], t


def test_cn_first_after_reporting_comma():
    for t, expected in [
        ('答辩称，（一）原判无误。（二）请求驳回。', ['（一）', '（二）']),
        ('认为, 1.本院有权审理。2.请求不成立。', ['1.', '2.']),
        ('理由，1.35元。2.不带列表。', []),
        ('辩称，一、请求不能成立。一、二审法院认定的事实清楚。二、证据确实。', ['一、', '二、']),
        ('辩称，一、二审法院认定的事实清楚。', []),
        ('问题，1.需要审查。3.其他。', []),
        ('理由，（一）何以认定。\n\n（二）如何计算。', ['（一）', '（二）']),
    ]:
        b, st = build(G, GAZETTE.replace('上诉人甲不服判决。', t))
        assert st[0]['valid'] and st[0]['replay']
        assert [n['label_raw'] for n in b.rows('node') if n.get('label_raw')] == expected + ['一、', '二、'], t


def test_cn_quoted_and_abridged_series():
    # Labels in the reported material are addresses, not a new final order.
    for t, expected in [
        ('原文：“1.甲；2.乙。”', ['1.', '2.']),
        ('理由：“一、甲。二、乙。”', ['一、', '二、']),
        ('答复：“（1）同意；（2）不同意。”', ['（1）', '（2）']),
        ('摘录：……（二）甲……（三）乙……', ['（二）', '（三）']),
        ('原文：1.甲......2.乙。', ['1.', '2.']),
        ('摘录：“1.35元；2.55元。”', []),
        ('摘录：“1.甲。”另有意见。', []),
        ('摘录：……（一）项和（二）项。', []),
        ('理由：一、事实。综上，一、二审判决均应维持。\n\n二、意见。', ['一、', '二、']),
        ('原文：甲。一、二审判决均应维持。\n\n二、意见。', ['二、']),
    ]:
        b, st = build(G, GAZETTE.replace('上诉人甲不服判决。', t))
        assert st[0]['valid'] and st[0]['replay']
        assert [n['label_raw'] for n in b.rows('node') if n.get('label_raw')] == expected + ['一、', '二、'], t


def test_cn_series_with_multiblock_items():
    for t, expected in [
        ('认为：（一）事实。\n\n另查明。\n\n（二）理由。', ['（一）', '（二）']),
        ('原文：\n\n“1.事实。\n\n补充。\n\n另查明。\n\n2.理由。”', ['1.', '2.']),
        ('摘录：……（二）事实。\n\n另查明。\n\n（三）意见。', ['（二）', '（三）']),
        ('仅有。1.意见。\n\n另查明。\n\n2.理由。', ['2.']),
    ]:
        b, st = build(G, GAZETTE.replace('上诉人甲不服判决。', t))
        assert st[0]['valid'] and st[0]['replay']
        assert [n['label_raw'] for n in b.rows('node') if n.get('label_raw')] == expected + ['一、', '二、'], t


def test_cn_implicit_introductions_and_quote_scope():
    for t, expected in [
        ('应支付（1）本金；（2）利息；以及（3）费用。', ['（1）', '（2）', '（3）']),
        ('事项，即（一）事实；（二）理由。', ['（一）', '（二）']),
        ('请求1.维持；2.驳回。', ['1.', '2.']),
        ('审查认为，（一）经审理。\n\n查明事实。\n\n（二）理由。', ['（一）', '（二）']),
        ('查明，一、原文：“一、甲；二、乙。”\n\n二、理由。', ['一、', '一、', '二、', '二、']),
        ('对“一、甲”部分有异议，对“二、乙”部分无异议。', []),
        ('原文：“1.甲”“2.乙”', ['1.', '2.']),
        ('两项决定（1）项和（2）项。', []),
        ('《规定（一）》及《规定（二）》。', []),
        ('请求1.06元；2.00元。', []),
    ]:
        b, st = build(G, GAZETTE.replace('上诉人甲不服判决。', t))
        assert st[0]['valid'] and st[0]['replay']
        assert [n['label_raw'] for n in b.rows('node') if n.get('label_raw')] == expected + ['一、', '二、'], t


def test_cn_weak_separators_require_neighbour():
    for t, expected in [
        ('诉请：一、甲。二、乙（至三月）三、丙。', ['一、', '二、', '三、']),
        ('内容为：（1）甲（参见《规定》）（2）乙。', ['（1）', '（2）']),
        ('费用：“1.本金500元 2.利息50元”。', ['1.', '2.']),
        ('请求：1.甲；2.赔偿500元，3.利息。', ['1.', '2.', '3.']),
        ('诉请：1.按金额500元，2.5%计算。', []),
        ('诉请第（一）（二）（三）（四）（九）项。', []),
        ('原审判决第（一）（四）项。', []),
        ('《解释（一）》及《解释（二）》均适用。', []),
    ]:
        b, st = build(G, GAZETTE.replace('上诉人甲不服判决。', t))
        assert st[0]['valid'] and st[0]['replay']
        assert [n['label_raw'] for n in b.rows('node') if n.get('label_raw')] == expected + ['一、', '二、'], t


def test_cn_year_led_items_and_class_codes():
    # Items that open with a year (2.2001年) are siblings, not decimals.
    # A bracketed three-digit number is a class code, not an item.
    for t, expected in [
        ('理由是：（一）认定有误。1.甲不能成立。2.2001年4月9日的清单不构成结算。（二）适用法律错误。', ['（一）', '1.', '2.', '（二）']),
        ('另查明：\n\n1.1995年1月25日，签订合同。\n\n2.1997年1月17日，签订补充协议。', ['1.', '2.']),
        ('分类如下：（一）项下100元为工程款。（二）项下200元为借款。', ['（一）', '（二）']),
        ('资源量（332+333）总量1万吨，其中（332）资源量1万吨；（333）资源量2万吨。', []),
        ('利率为：1.2001%计算。', []),
        ('对于（三）项下款项，不予认定。', []),
        ('原审判决第（一）项下款项。', []),
    ]:
        b, st = build(G, GAZETTE.replace('上诉人甲不服判决。', t))
        assert st[0]['valid'] and st[0]['replay']
        assert [n['label_raw'] for n in b.rows('node') if n.get('label_raw')] == expected + ['一、', '二、'], t


def test_cn_half_brackets_two_level_and_bare_numbers():
    # 1）... and 1.1、... series are items; a lone "3." block keeps its text.
    for t, expected in [
        ('理由如下：1）发明名称不同。2）权利要求不同。', ['1）', '2）']),
        ('总金额463万元，其中1)本金413万元;2)受理费11万元;3)鉴定费14万元。', ['1)', '2)', '3)']),
        ('各方达成如下协议：1.1、甲借款；1.2、乙抵债；2.1、共同评估；2.2、协议确认。', ['1.1、', '1.2、', '2.1、', '2.2、']),
        ('支架构件（8）的结构。权利要求（3）不同。', []),
        ('数值为1.1、2.2和3.3。', []),
    ]:
        b, st = build(G, GAZETTE.replace('上诉人甲不服判决。', t))
        assert st[0]['valid'] and st[0]['replay']
        assert [n['label_raw'] for n in b.rows('node') if n.get('label_raw')] == expected + ['一、', '二、'], t
    t = '证据如下：\n\n1.甲申请书；\n\n2.乙申请书；\n\n3.\n\n丙借条若干份。'
    b, st = build(G, GAZETTE.replace('上诉人甲不服判决。', t))
    assert st[0]['valid'] and st[0]['replay']
    ns = [n for n in b.rows('node') if n.get('label_raw') == '3.']
    assert len(ns) == 1
