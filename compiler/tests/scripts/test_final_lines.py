"""The last numbered point does not govern a whole-notice commencement."""
import pytest

from compiler.frontends.scripts import b1


def parsed(gid, text):
    data = text.encode()
    digest = b1.sha(data)
    out = {'tree': []}
    marks = b1.read_marks(gid, data)
    rec = dict(gid=gid, unit='n:xx', act=1, file='x.md')
    b1.nodes(out, 't:' + '1' * 64, data, digest, marks, rec, 'w:x')
    ix = b1.checks.Index(b1.Bundle(manifest={}, tables=out, blobs={digest: data}))
    assert b1.checks.c03_ord(ix)["ok"]
    assert b1.checks.c02_content_model(ix)["ok"]
    assert b1.checks.c02_roles(ix)["ok"]
    assert b1.checks.c03_replay(ix)['ok']
    assert b1.checks.c03_inside_parent(ix)['ok']
    assert b1.checks.c03_sibling_overlap(ix)['ok']
    return ix.nodes


@pytest.mark.parametrize('gid,final', [
    ('zh-Hans/1', '本意见自2023年6月1日起施行，有效期三年。'),
    ('zh-Hant/1', '本辦法自發布之日起實施。'),
    ('zh-Hans/1', '本工作方案从公布之日起执行。'),
])
@pytest.mark.parametrize('responsible', ['', '（市卫健委、市民政局）'])
def test_notice(gid, final, responsible):
    body = '## 四、\n\n监督管理\n\n（三）加强监督。' + responsible + '\n\n'
    nodes = parsed(gid, body + final + '\n')
    p = [n for n in nodes if n['kind'] == 'paragraph']
    assert len(p) == 2
    assert p[0].get('label_raw') == '四'
    assert p[1]['segments'][0][1] == len(body.encode())
    assert p[1]['label_source'] == 'counted'
    assert p[1]['parent_key'] == p[0]['parent_key']


@pytest.mark.parametrize('opening', ['## 六、', '六、附则', '六、实施时间', '六、其他',
                                     '六、\n\n## 2．', '六、协议条款如下：', '六、\n\n附则'])
def test_no_promotion_of_numbered_commencement(opening):
    nodes = parsed('zh-Hans/1', opening + '\n\n本意见自印发之日起施行。\n')
    assert len([n for n in nodes if n['kind'] == 'paragraph']) == 1


def test_no_promotion_of_references():
    text = '一、说明。\n\n本局自行或委託办理。\n\n本办法实施过程中的问题。\n'
    assert len([n for n in parsed('zh-Hans/1', text) if n['kind'] == 'paragraph']) == 1


@pytest.mark.parametrize('tail', ['', 'აჭარის ავტონომიური რესპუბლიკის დროშა\nაჭარის ავტონომიური რესპუბლიკის გერბი\n'])
def test_ge_execution_and_captions(tail):
    body = '## მუხლი 4\nეს კანონი ძალაში შედის გამოქვეყნებისთანავე.\n'
    end = 'ჩაქვი,\n2018 წლის 21 მარტი\n№68-უ.ს.რ.ს.\n'
    nodes = parsed('ka-Geor/1', body + end + tail)
    final = [n for n in nodes if n['kind'] in ('signature', 'heading')]
    assert [n['kind'] for n in final] == ['signature'] + ['heading'] * len(tail.splitlines())
    for node, line in zip(final, [end] + tail.splitlines()):
        assert node['segments'][0][1] == len((body + end + tail).split(line)[0].encode())


def test_ge_not_execution():
    text = '## მუხლი 1\nჩაქვი,\n2018 წლის 21 მარტი\nსაქართველოს დროშა\n'
    assert not [n for n in parsed('ka-Geor/1', text) if n['kind'] in ('signature', 'heading')]


@pytest.mark.parametrize('prefix', ['1. Տեքստ\n', 'Վերնագիր\n', '## 1. Տեքստ\n'])
def test_numbered_print_folios(prefix):
    txt = prefix + 'գիրք\n\f    2\n\nև տեքստ\n\f3\r\nվերջ։\n2. Այլ\n'
    data = txt.encode()
    rows = parsed('hy-Armn/1', txt)
    folios = [n for n in rows if n['kind'] == 'furniture']
    assert len(folios) == 2
    for n, value in zip(folios, [b'2', b'3']):
        _, a, b, _ = n['segments'][0]
        assert data[a:b].startswith(b'\f') and data[a:b].strip() == value
    assert any(len(n['segments']) == 3 for n in rows)


def test_no_folio_from_numbered_clause():
    assert not [n for n in parsed('hy-Armn/1', '1. մեկ\n\f 2. երկու\n\n 3\n') if n['kind'] == 'furniture']


def test_ge_dotted_letters():
    text = ('## მუხლი 13. პროგრამები\n## 1. აღწერა\nა) პროგრამა: ა\n'
            'ა.ა) ქვეპროგრამა: ა\nა.ბ.)ქვეპროგრამა: ბ\nბ) სხვა\n## 2. სხვა\n')
    rows = parsed('ka-Geor/1', text)
    levels = [(n['kind'], n.get('label_raw')) for n in rows if n['kind'] in ('paragraph', 'subparagraph', 'point')]
    assert levels == [('paragraph', '1.'), ('subparagraph', 'ა)'), ('point', 'ა.ა)'),
                      ('point', 'ა.ბ.)'), ('subparagraph', 'ბ)'), ('paragraph', '2.')]


@pytest.mark.parametrize('gid', ['zh-Hant/1', 'zh-Hans/1'])
def test_enumeration_not_decimal(gid):
    rows = parsed(gid, '一、通報：\n（一）管制：\n1、公告。\n 2、1999受理案件管制。\n 3、公告。\n3.14萬元。\n')
    assert [n['label_raw'] for n in rows if n['kind'] == 'point'] == ['1', '2', '3']


def test_notice_fields():
    rows = parsed('zh-Hant/1', '說　　明：\n目的\n辦　　法：\n新訂規定\n')
    assert len([n for n in rows if n['kind'] == 'heading']) == 2
    assert len([n for n in rows if n['kind'] == 'paragraph']) == 2


def test_notice_numeric_columns():
    rows = parsed('zh-Hant/1', '一\xa0\xa0通知。\n二\xa0\xa0本會：\n (一) 內容\n  1\xa0公告。\n  2\xa0發布。\n三\xa0\xa0另訂。')
    assert [n['label_raw'] for n in rows if n['kind'] == 'paragraph'] == ['一', '二', '三']
    assert [n['label_raw'] for n in rows if n['kind'] == 'point'] == ['1', '2']


def test_no_single_column():
    rows = parsed('zh-Hant/1', '一\xa0\xa0百萬元。\n三 年。\n')
    assert not any(n.get('label_raw') for n in rows)


@pytest.mark.parametrize('gid,issuer', [
    ('zh-Hans/1', '区人民政府办公室'), ('zh-Hant/1', '市政府辦公室')])
@pytest.mark.parametrize('notes', ['', '（此件公开发布）\n', '抄送：各局。\n市政府办公室  2020年1月3日印发\n'])
def test_city_execution(gid, issuer, notes):
    body = '一、管理。\n二、實施。\n'
    execution = '特此通知。\n' + issuer + '\n2020年1月2日\n' + notes
    rows = parsed(gid, body + execution)
    assert [n['segments'][0][1] for n in rows if n['kind'] == 'signature'] == [len(body.encode())]


def test_plan_after_date():
    prefix = '四、需公布。\n2020年1月2日\n'
    plan = '市政府工作实施方案\n'
    rows = parsed('zh-Hans/1', prefix + plan + '为了管理。\n## 一、目的\n')
    assert [(n['kind'], n['segments'][0][1]) for n in rows if n['parent_key']][-3:] == [
        ('heading', len(prefix.encode())), ('paragraph', len((prefix + plan).encode())),
        ('paragraph', len((prefix + plan + '为了管理。\n').encode()))]


def test_catalogue_pointer():
    text = ('一律废止。\n附件：市政府规范性文件目录\n市人民政府\n2020年2月3日\n'
            '市政府规范性文件目录\n1.《工作计划》。\n2.《其他工作计划》。\n')
    rows = parsed('zh-Hans/1', text)
    title = text.rindex('市政府规范性文件目录')
    assert [n['segments'][0][1] for n in rows if n['kind'] == 'annex'] == [len(text[:title].encode())]
    assert len([n for n in rows if n['kind'] == 'signature']) == 1


@pytest.mark.parametrize('clause', ['办公室印发的文件。\n2020年2月3日\n', '市人民政府\n2020年2月3日\n完成项目。\n',
                                    '市人民政府\n2020年2月3日起执行。\n'])
def test_date_alone_is_not_a_signature(clause):
    assert not any(n['kind'] == 'signature' for n in parsed('zh-Hans/1', '第一条  内容。\n' + clause))


def test_ukrainian_page_counter():
    rows = parsed('uk-Cyrl/1', '1. Приклад\n\f   2\nтекст\n\f 2. Назва\n')
    assert len([n for n in rows if n['kind'] == 'furniture']) == 1


def at(nodes, text, target):
    offset = len(text[:text.index(target)].encode())
    return next(n for n in reversed(nodes) if any(a <= offset < b for _, a, b, _ in n['segments']))


@pytest.mark.parametrize('title', [
    '«1.13. ԳԻՆԵԿՈԼՈԳԻԱԿԱՆ ԿԱԲԻՆԵՏ', '«4․1. ՏՐԱՆՍՊՈՐՏԱՅԻՆ ՄԻՋՈՑ', '«ՑԱՆԿ N 2.1',
    '«Ձև N 1\n\n  ՓՈԽԸՄԲՌՆՄԱՆ ՀՈՒՇԱԳԻՐ', '«Ձև N 1',
    '«ՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ ԿԱՌԱՎԱՐՈՒԹՅՈՒՆ\n    Ո Ր Ո Շ ՈՒ Մ',
])
def test_replacement_title(title):
    text = ('1. Փոփոխություն\n 1) շարադրել հետևյալ խմբագրությամբ.\n    ' + title +
            '\n\n  ք. Երևան\n2. Կարգը\n')
    ns = parsed('hy-Armn/1', text)
    h = at(ns, text, title)
    assert h['kind'] == 'heading' and at(ns, text, title.splitlines()[-1]) == h
    assert at(ns, text, 'ք. Երևան')['kind'] == 'paragraph'
    assert at(ns, text, 'շարադրել')['kind'] == 'paragraph'


@pytest.mark.parametrize('title', ['„მუხლი 3. წესი', ',,მუხლი 3', '„მუხლი 3.', 'მუხლი 3. წესი'])
def test_ge_amended_text(title):
    text = ('## მუხლი 1\n## 1. ცვლილება\nა) შემდეგი რედაქციით:\n\n' + title +
            '\n\nდამტკიცდეს:\n## 1. პირველი\n## მუხლი 2\nბოლო\n')
    ns = parsed('ka-Geor/1', text)
    h = at(ns, text, title)
    assert h['kind'] == 'heading' and h['label_raw'] == 'მუხლი 3'
    assert at(ns, text, 'დამტკიცდეს')['kind'] == 'paragraph'
    assert [n.get('label_raw') for n in ns if n['kind'] == 'provision'] == ['მუხლი 1', 'მუხლი 2']


def test_ge_joined_bridge():
    text = '## მუხლი 19. პირველი\nა) ერთია.\nმუხლი20. წესი\n## 1. ახალი\n## მუხლი 21. ბოლო'
    ns = parsed('ka-Geor/1', text)
    assert [n.get('label_raw') for n in ns if n['kind'] == 'provision'] == ['მუხლი 19', 'მუხლი20', 'მუხლი 21']
    assert at(ns, text, 'მუხლი20')['ext']['label'] == '20'


def test_quoted_references_are_not_titles():
    for gid, line in [('ka-Geor/1', ',,მუხლი 3“'), ('hy-Armn/1', '«3) ԱՏԳ ԱԱ 8415-8417'),
                      ('hy-Armn/1', '«ՀՀ»')]:
        text = '1. Փոփոխություն\n' + line + '\n2. Կարգը\n'
        assert at(parsed(gid, text), text, line)['kind'] != 'heading'


@pytest.mark.parametrize('issuer', ['市人民代表大会法制委员会\n   ', '市人大常委会   '])
def test_signed_inventory_with_signed_attachment(issuer):
    text = ('关于备案的通知\n市人大常委会：\n请审查。\n附件：\n关于印发《代表辞职办法》的通知\n' +
            issuer + '2019年5月22日\n附件：\n关于印发《代表辞职办法》的通知\n各单位：\n现予印发。\n'
            '市人大常委会\n  2019年5月20日\n代表辞职办法\n## 第一条\n第一项。\n')
    ns = parsed('zh-Hans/1', text)
    sigs = [n for n in ns if n['kind'] == 'signature']
    (annex,) = [n for n in ns if n['kind'] == 'annex']
    assert len(sigs) == 2 and sigs[1]['parent_key'] == annex['node_key'] != sigs[0]['parent_key']
    assert at(ns, text, '代表辞职办法\n##')['kind'] == 'heading'
    assert at(ns, text, '现予印发')['kind'] == at(ns, text, '请审查')['kind'] == 'paragraph'


@pytest.mark.parametrize('tail', ['（此件公开发布）\n附件\n地价标准\n', '```text\n附件\n地价标准\n', ''])
def test_signed_inventory_notice(tail):
    text = ('市人民政府通知\n各街，市政府各部门：\n   根据有关要求，\n实施新标准。\n'
            '   各有关部门应落实。\n  具体情况另行通知。\n  附件：1.地价标准\n   2.申请表\n'
            '  市人民政府\n  2020 年 5 月 10 日\n' + tail)
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, '2020')['kind'] == 'signature'
    assert at(ns, text, '市人民政府通知')['kind'] == 'heading'
    assert at(ns, text, '根据') == at(ns, text, '实施') != at(ns, text, '各有关部门') != at(ns, text, '具体情况')
    assert at(ns, text, '附件：')['kind'] == 'paragraph'
    assert len([n for n in ns if n['kind'] == 'annex']) == bool(tail)


@pytest.mark.parametrize('issuer', ['市人民政府办公室\n', ''])
def test_signed_notice_front(issuer):
    text = ('印发通知\n区政府各部门：\n请认真贯彻落实。\n' + issuer + '2021年3月1日\n（此件公开发布）\n'
            '区环境保护\n管理细则（试行）\n为加强管理，制定本细则。\n## 第一条\n范围。\n')
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, '2021')['kind'] == 'signature'
    assert at(ns, text, '请认真')['kind'] == at(ns, text, '为加强')['kind'] == 'paragraph'
    assert at(ns, text, '区环境') == at(ns, text, '管理细则')


@pytest.mark.parametrize('title', ['管理办法\n（2022修订版）', '改善计划\n“5+1”实施方案',
                                    '《管理办法》', '管理实 施 办 法', '道路通行通告'])
def test_signed_notice_preface(title):
    text = ('印发通知\n各县：\n《管理办法》经研究同意，\n现印发给你们。\n市人民政府办公室\n2023年3月1日\n' +
            title + '\n为加强管理，制定本办法。\n本办法所称机关另行规定。\n## 第一条\n范围。')
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, '现印发')['kind'] == at(ns, text, '经研究')['kind'] == 'paragraph'
    assert at(ns, text, '2023年')['kind'] == 'signature'
    assert at(ns, text, title + '\n为加强') == at(ns, text, title[-2:] + '\n为加强')
    assert at(ns, text, '为加强')['kind'] == at(ns, text, '本办法所称')['kind'] == 'paragraph'
    assert at(ns, text, '为加强') != at(ns, text, '本办法所称')


@pytest.mark.parametrize('listing', ['附件：1.登记表\n2.清单', '附件：\n## 1．\n登记表\n## 2．\n清单'])
def test_signed_inventory_list(listing):
    text = ('关于登记的通知\n各单位：\n现予印发。\n' + listing + '\n市人民政府\n2022年2月1日\n')
    ns = parsed('zh-Hans/1', text)
    assert [at(ns, text, t).get('label_raw') for t in ['登记表', '清单']] == ['1', '2']


def test_signed_displayed_items():
    text = ('关于登记的通知\n各单位：\n现予印发。\n市人民政府\n2022年2月1日\n关于登记的办法\n为加强管理。\n'
            '## 1.\n范围。\n## 2.\n日期。')
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, '2022年')['kind'] == 'signature'
    assert [at(ns, text, t).get('label_raw') for t in ['范围', '日期']] == ['1', '2']


def test_zh_display_dash_one():
    text = '管理办法\n## 第—条\n第—条总则。\n## 第二条\n第二条范围。'
    ns = parsed('zh-Hans/1', text)
    assert [n.get('label_raw') for n in ns if n['kind'] == 'provision'] == ['第—条', '第二条']
    assert at(parsed('zh-Hans/1', text.split('## 第二')[0]), text, '第—条').get('label_raw') != '第—条'


def test_zh_notice_to_untitled_directives():
    text = ('公告\n第2号\n 《本决定》于上月\n通过，今日施行。\n市人大常委会\n2023年1月4日\n'
            '为推进工作，作出如下决定：\n## 一、\n发布。\n## 二、\n施行。')
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, '《本决定》')['kind'] == at(ns, text, '为推进')['kind'] == 'paragraph'
    assert at(ns, text, '2023')['kind'] == 'signature'


def test_zh_notice_contents_separate():
    text = ('市公告\n《管理办法》公布。\n市人大常委会\n2023年1月4日\n管理办法\n（会议通过）\n'
            '目录\n第一章  总则\n第二章  附则\n第一章  总则\n## 第一条\n目标。')
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, '目录') != at(ns, text, '管理办法\n（')
    assert at(ns, text, '目录')['kind'] == 'heading'


@pytest.mark.parametrize('gid,article,tail', [
    ('ar-Arab/1', 'مادة 5\nينشر في الجريدة الرسمية.',
     'الموقع\nرئيس مجلس النواب\nمجلس النواب\nصدر في: 15 ربيع الآخر\nالموافق: 27-09-2026'),
    ('sr-Cyrl/1', '## Члан 5.\nОдлука ступа на снагу.',
     'Број: 01-022-186/15\nДатум: 01.12.2015. године'),
    ('sr-Cyrl/1', '## Члан 4.\nОва Одлука ступа на снагу.',
     'I/01 Број: 020-168/2021\nУ граду, 26. 11. 2021.'),
])
def test_execution_tail(gid, article, tail):
    ns = parsed(gid, article + '\n' + tail)
    assert [n['segments'][0][1] for n in ns if n['kind'] == 'signature'] == [len(article.encode()) + 1]


@pytest.mark.parametrize('gid,text', [
    ('sr-Cyrl/1', '## Члан 4.\nБрој: 1\nОдлука ступа на снагу.'),
    ('sr-Cyrl/1', '## Члан 4.\nБрој: 020-168/2021\n## Члан 5.\nОдлука ступа на снагу.'),
    ('ar-Arab/1', 'مادة 5\nصدر في النص حكم ينشر في الجريدة الرسمية.'),
])
def test_tail_negatives(gid, text):
    assert not any(n['kind'] == 'signature' for n in parsed(gid, text))


def test_broken_ja_reference_in_numbered_paragraph():
    ns = parsed('ja-Jpan/1', '第４条\n適用しない。\n２\n行政手続条例第３条\n、\n第４条\n及び\n第33条第５項\nに定める。')
    assert [n.get('label_raw') for n in ns if n['kind'] == 'paragraph'] == ['２']
    assert len([n for n in ns if n['kind'] == 'provision']) == 1


def test_broken_ja_supplement_field():
    ns = parsed('ja-Jpan/1', '附則\n２　なお従前の例による。\n（年度の特例）\n３\n別表\n第３項第２号オの手数料の欄中「10円」とあるのは、「20円」とする。\n４\n別表\n第３項第２号オの手数料の欄中「10円」とあるのは、「20円」とする。')
    assert [n.get('label_raw') for n in ns if n['kind'] == 'paragraph'] == ['２', '３', '４']


def test_broken_ja_table_column():
    ns = parsed('ja-Jpan/1', '第４条\n次のとおり。\n期間（時間を含む。）\n２\n地震\n３\n水害')
    assert not any(n['kind'] == 'paragraph' for n in ns)


def test_el_quoted_clause_after_leading_colon():
    text = '## 2. σύμφωνα με το\n## άρθρο 227 του Ν. 3852/2010:\n\n «   1. Οποιοσδήποτε έχει έννομο συμφέρον\n## 2. Προσφυγή'
    ns = parsed('el-Grek/1', text)
    assert [n.get('label_raw') for n in ns if n['kind'] == 'paragraph'] == ['2.', '1.', '2.']
    assert not any(n['kind'] == 'provision' for n in ns)


def test_el_fee_grid_before_numbered_rows():
    text = ('## 2. Η άδεια ισχύει.\n\n  ΔΡΑΣΤΗΡΙΟΤΗΤΑ     ΠΟΣΟ    ΠΑΡΑΤΗΡΗΣΕΙΣ\n'
            '• 100,00€ ανά έτος\n•   1α.  Για όσους\n1β. Για μηχανοκίνητα\n## 2. Για τα υπόλοιπα')
    ns = parsed('el-Grek/1', text)
    assert [n.get('label_raw') for n in ns if n['kind'] == 'paragraph'] == ['2.', None, '1α.', '1β.', '2.']
    assert len([n for n in ns if n.get('ext', {}).get('reading') == 'amount']) == 1
    assert [n['segments'][0][1] for n in ns if n['kind'] == 'heading'] == [text.encode().index(b'  ')]


@pytest.mark.parametrize('chapter', ['თავი I. ზოგადი დებულებები', 'თავი VIII1\nსხვა წესები'])
def test_ge_chapter_gap(chapter):
    text = '## მუხლი 1\nა) წესი.\n' + chapter + '\n## მუხლი 2\nბოლო.'
    ns = parsed('ka-Geor/1', text)
    h = at(ns, text, chapter)
    assert h['kind'] == 'heading' and h['label_raw'] == ' '.join(chapter.split()[:2]).rstrip('.')
    assert at(ns, text, 'ბოლო.')['kind'] == 'provision'


def test_ge_form_parts():
    text = '## მუხლი 1\nწესი.\nდანართი №3\nნაწილი I\nქვითარი\nნაწილი II\nოქმი'
    ns = parsed('ka-Geor/1', text)
    assert at(ns, text, 'ნაწილი II')['kind'] == 'heading'
    assert at(ns, text, 'ქვითარი')['kind'] == 'paragraph'


@pytest.mark.parametrize('gid,body', [
    ('ka-Geor/1', '## მუხლი 1\n## 1. ახალი\nა) პირველი\nბ) მეორე\n'),
    ('hy-Armn/1', '## 1. Փոփոխություն\n')])
def test_marked_parenthesized_items(gid, body):
    text = body + '## 1) abc\n## 2) def\n'
    ns = parsed(gid, text)
    assert [at(ns, text, label).get('label_raw') for label in ('1)', '2)')] == ['1)', '2)']


@pytest.mark.parametrize('caption', ['«\nՁԵՎ\nՏՐԱՆՍՊՈՐՏԱՅԻՆ ՄԻՋՈՑԻ', 'ՀՀ ՆԵՐՔԻՆ ԳՈՐԾԵՐԻ ՆԱԽԱՐԱՐ',
                                     'Դ Ի Մ ՈՒ Մ', 'ԱՎԱԳ ԲՈՒԺԱՇԽԱՏՈՂԻ ԿԱԲԻՆԵՏ',
                                     '«ԿԱՆՈՆԱԿԱՐԳ\n\f    2\nԱՌԱՋԱՐԿՆԵՐԻ ՄԱՍԻՆ',
                                     'ԳՅՈՒՂԱՏՆՏԵՍԱԿԱՆ ՆՊԱՏԱԿՈՎ ՋՐՕԳՏԱԳՈՐԾՄԱՆ\nՀԱՄԱՐ ՊԱՀԱՆՋՎՈՂ ՓԱՍՏԱԹՂԹԵՐԻ ՑԱՆԿ'])
def test_am_grouped_form_title(caption):
    text = '1. Փոփոխություն\n1) շարադրել\n2) լրացնել\n' + caption + '\nք. Երևան\n2. Կարգը\n'
    ns = parsed('hy-Armn/1', text)
    assert at(ns, text, caption.splitlines()[-1])['kind'] == 'heading'
    assert at(ns, text, 'ք. Երևան')['kind'] == 'paragraph'
    assert at(ns, text, 'լրացնել')['label_raw'] == '2)'


def test_am_single_order():
    text = 'Ո Ր Ո Շ ՈՒ Մ\nՓՈՓՈԽՈՒԹՅՈՒՆՆԵՐ ԿԱՏԱՐԵԼՈՒ ՄԱՍԻՆ\n1. Կարգը\nՀԱՅԱՍՏԱՆԻ ՀԱՆՐԱՊԵՏՈՒԹՅԱՆ\nՎԱՐՉԱՊԵՏ\n'
    ns = parsed('hy-Armn/1', text)
    assert at(ns, text, 'Կարգը').get('label_raw') == '1.'


@pytest.mark.parametrize('tail', [
    '公开方式：主动公开\n抄送：市各局，\n各团体。\n市政府办公室秘书科 2021年4月3日印发',
    '| 抄送：市人大常委会办公室 |\n| --- |\n| 市人大常委会 2021 年 4 月 3 日印发 |',
    '分送：各部门。\n━━━━━━━━\n市政府办公室 2021年 4 月 日印发\n━━━━━━━━',
    '抄送：各部门。\n市政府办公室 2021年4月3日',
    '市政府办公室\n2021年4月3日印发',
    '市政府办公室 2021年4月3日印发\n英文版：\n管理办法.pdf',
    '县改革工作领导小组 2021 年 4 月 3 日\n— 4 —\n附件 2\n细则',
])
def test_publication_block(tail):
    text = '## 第二条\n本办法自公布之日起施行。\n' + tail + '\n'
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, tail)['kind'] == 'signature'
    assert at(ns, text, '日印发' if '印发' in text else '2021')['kind'] == 'signature'
    assert len([n for n in ns if n['kind'] == 'signature']) == 1


def test_two_notices_separated_by_imprint():
    text = ('各单位：\n现将决定予以公布。\n市政府 2021年12月7日\n市政府办公室 2021年12月7日印发\n'
            '市 人 民 政 府\n市政函〔2021〕3 号\n关于管理办法的议案\n市人大常委会：\n'
            '现提请审议。\n附件 1\n管理办法\n## 第一条\n范围。\n')
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, '市政府 2021')['kind'] == 'signature'
    assert at(ns, text, '议案')['kind'] == 'heading'
    assert at(ns, text, '现提请')['kind'] == 'paragraph'


@pytest.mark.parametrize('counter', ['— 2 —', '-3-'])
def test_counter_between_clauses(counter):
    text = f'## 第一条\n（一）范围；\n{counter}\n（二）责任。\n'
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, counter)['kind'] == 'furniture'
    assert at(ns, text, '责任')['kind'] != 'furniture'


@pytest.mark.parametrize('prefix,number', [('十', '11'), ('二十', '21')])
def test_repeated_horizontal_stroke(prefix, number):
    text = (f'## 第{prefix}条\n正文。\n## 第{prefix}—条\n第{prefix}—条  范围。\n'
            f'## 第{prefix}二条\n责任。\n')
    ns = parsed('zh-Hans/1', text)
    n = at(ns, text, f'## 第{prefix}—条')
    assert n.get('label_raw') == f'第{prefix}—条'
    assert n['ext']['label'] == number
    assert len([n for n in ns if n['kind'] == 'provision']) == 3
    ns = parsed('zh-Hans/1', text.replace('二条', '三条'))
    assert len([n for n in ns if n['kind'] == 'provision']) == 2


def test_catalogue_after_inventory_signature():
    text = ('各单位：\n现予公告。\n附件：本市决定废止的文件目录\n市政府\n2021年4月3日\n'
            '本市决定废止的文件目录\n1.《工程条例》\n2.《管理办法》\n公开方式：主动公开\n'
            '市政府办公室 2021年4月3日印发\n英文版：Notice of the announcement.docx\n')
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, '附件：')['kind'] == 'paragraph'
    assert at(ns, text, '2.《')['label_raw'] == '2'
    assert at(ns, text, '公开方式')['kind'] == 'signature'


@pytest.mark.parametrize('mark', ['## ', ''])
def test_parts_cut_before_prose(mark):
    text = ('实施细则\n' + mark + '第一部分 总则\n本细则适用于本市。\n' + mark +
            '第二部分 具体内容\n## 一、活动。\n## 二、检查。\n' + mark + '第三部分 附则\n1.由市政府负责解释。\n2.自发布施行。')
    ns = parsed('zh-Hans/1', text)
    assert [at(ns, text, t).get('label_raw') for t in ['总则', '具体内容', '附则']] == ['第一部分', '第二部分', '第三部分']
    assert at(ns, text, '适用于')['kind'] == 'paragraph'
    assert at(ns, text, '解释')['label_raw'] == '1'


def test_different_instruments_before_articles():
    text = ('管理制度\n一、总则\n（一）适用于本市。\n二、附则\n（一）自发布施行。\n'
            '本市建设项目\n验收制度\n第一章 总则\n## 第一条\n本制度适用于本市。\n一、范围。\n二、内容。')
    ns = parsed('zh-Hans/1', text)
    assert [at(ns, text, t).get('label_raw') for t in ['总则', '附则']] == ['一', '二']
    assert at(ns, text, '验收制度')['kind'] == 'heading'
    assert at(ns, text, '验收制度') != at(ns, text, '第一章')
    article = next(n for n in ns if n['kind'] == 'provision')
    assert at(ns, text, '范围')['parent_key'] == article['node_key']


def test_fused_notice_attachment():
    text = ('通知\n## 一、\n修改第十一条。\n## 二、\n本通知自公布之日起施行。附件：项目管理办法（试行）'
            '2019年4月22日附件:项目管理办法（试行）第一章总则\n## 第一条\n本办法适用于本市。')
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, '修改').get('label_raw') == '一'
    assert at(ns, text, '施行').get('label_raw') == '二'
    assert [at(ns, text, t)['kind'] for t in ('附件：', '4月', '附件:', '第一章')] == [
        'paragraph', 'signature', 'heading', 'heading']
    assert at(ns, text, '第一章').get('label_raw') == '第一章'


@pytest.mark.parametrize('listing', ['附件：\n## 1.\n范围\n## 2.\n标准', '附件：1.范围\n## 2.\n标准', '附件：1.范围\n2.标准'])
def test_inventory_before_attachment(listing):
    text = '通知\n一、公布。\n二、施行。\n' + listing + '\n附件1\n正文。'
    ns = parsed('zh-Hans/1', text)
    assert [at(ns, text, t).get('label_raw') for t in ['范围', '标准']] == ['1', '2']
    assert len([n for n in ns if n['kind'] == 'annex']) == 1


def test_contents_short_titles():
    text = ('管理办法\n目  录\n总  则\n计  划\n附  件\n总 则\n## 第一条\n规范。\n计 划\n## 第二条\n年度计划。'
            '\n附 则\n## 第三条\n施行。')
    ns = parsed('zh-Hans/1', text)
    for t in ['总 则', '计 划', '附 则']:
        assert at(ns, text, t)['kind'] == 'heading'
    assert at(ns, text, '计 划') != at(ns, text, '规范')


def test_unmarked_amendment_points_in_prose_attachment():
    text = ('## 第一条\n通知。\n附件：\n修改决定\n市人大决定作如下修改：\n一、将第一条修改为：“适用于全市。”\n'
            '二、删除第二条。\n附件2\n统计表\n一、范围\t地区\n二、数量\t12')
    ns = parsed('zh-Hans/1', text)
    assert at(ns, text, '作如下修改')['kind'] == 'paragraph'
    assert [at(ns, text, t).get('label_raw') for t in ['将第一', '删除']] == ['一', '二']
    assert at(ns, text, '数量')['kind'] == 'annex'
