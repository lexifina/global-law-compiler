"""Do not fill gaps in article numbers in held OCR transcriptions."""
import pytest

from .test_shared_boundaries import _nodes


_HEADER = ('---\ntitle: "合作协定"\nsource: "https://treaty.mfa.gov.cn/web/example"\n'
           'text_status: "OCR of the official PDF"\n---\n\n# 合作协定\n\n')


def _read(body, header=_HEADER):
    return _nodes(header + body, 'n:cn', lang='zh')[0]


@pytest.mark.parametrize('first', ['第|条', '第一祭', '第一末'])
def test_damaged_display(first):
    rows = _read('双方达成协议如下:\n' + first + '\n缔约双方成立委员会。\n'
                 '第二條\n委员会的职权。\n第三条所述并不适用。\n第三条\n费用。\n'
                 '第四杂\n工作人员。\n第五条\n本协定自签字之日起生效。\n'
                 '本协定于一九九九年六月十四日在北京签订。\n中华人民共和国政府代表\n'
                 '代表代表\n(签字) (签字)\n编者注：本件文本。\n附件一\n事项。')
    assert [n.get('label_raw') for n, s in rows if n['kind'] == 'provision'] == ['第二條', '第三条', '第五条']
    assert [s.splitlines()[0] for n, s in rows if n['kind'] == 'unparsed'] == [first, '第四杂']
    assert any(s.endswith('第三条所述并不适用。') for n, s in rows if n['kind'] == 'provision')
    assert [n['kind'] for n, s in rows[-3:]] == ['furniture', 'note', 'annex']
    assert rows[-3][1].startswith('本协定于')


def test_inline_printed_outliers():
    rows = _read('协议。\nI，范围\n第1条在本公约中，原条款有效。\n第2条1.义务。\n'
                 '第53条1.本公约内容。\n第4条1.缔约国。\n第5条1，生效。\n'
                 '完6末本公约缔约国。\n第1和2条所述。\n第7親。”协定。\n'
                 'V.国际援助\n第8条本公约以中文写成。\n1972年11月23日订于巴黎。')
    assert [n.get('label_raw') for n, s in rows if n['kind'] == 'provision'] == [
        '第1条', '第2条', '第4条', '第5条', '第8条']
    assert [s[:3] for n, s in rows if n['kind'] == 'unparsed'] == ['第53', '完6末', '第7親']
    assert any(n['kind'] == 'heading' and s == 'V.国际援助' for n, s in rows)
    assert rows[-1][0]['kind'] == 'furniture'


@pytest.mark.parametrize('text', [
    '第|条\n第二条和第三条。\n第三条所述事项。',
    '第一祭\n事项。\n第二条\n事项。\n第三条之二\n事项。',
    '第二条\n事项。\n第三条\n旧法。\n第二条\n新法。',
])
def test_reject_ambiguous_marks(text):
    assert not any(n.get('label_raw') or n['kind'] == 'unparsed' for n, _ in _read(text))


def test_no_implied_first_article():
    rows = _read('协定\n第二条\n本条所述。\n第三条\n生效。')
    assert [n.get('label_raw') for n, _ in rows if n['kind'] == 'provision'] == ['第二条', '第三条']
    assert not any(n['kind'] == 'unparsed' for n, _ in rows)
    assert not any(n.get('label_raw') for n, _ in _read('协定\n第二条\n甲。\n第三条\n乙。', header=''))


def test_numbered_execution_and_dated_term_are_article_text():
    rows = _read('第一条\n期限自签字之日起至\n一九八九年五月二十八日止。\n'
                 '第二条\n本协定于一九九九年六月十四日在北京签订，共两份。\n'
                 '中华人民共和国政府代表\n代表代表\n(签字)(签字)')
    assert rows[-2][1].endswith('共两份。')
    assert rows[-1][0]['kind'] == 'furniture'
    rows = _read('第一条\n事项。\n第二条\n期限自签字之日起至\n'
                 '一九八九年五月二十八日止，如要求延长，应书面提出。\n'
                 '本协定于一九八七年六月十四日在北京签订。\n代表代表\n(签字)(签字)')
    assert rows[-2][1].endswith('书面提出。') and rows[-1][0]['kind'] == 'furniture'


def test_no_label_for_trailing_damaged_display():
    rows = _read('第一条\n事项。\n第二条\n期限。\n第四杂\n范围。\n'
                 '本谅解备忘录于一九九九年六月十四日在北京签订。\n代表代表\n(签字)(签字)')
    assert rows[-2][0]['kind'] == 'unparsed' and rows[-2][1].startswith('第四杂')
    assert rows[-1][1].startswith('本谅解备忘录')


@pytest.mark.parametrize('execution,offices', [
    ('本議定書於一九五五年七月日在甲地籤宇,共兩份', '政府金權代表政府金權代表'),
    ('本共同条件玉1957年3月8日在甲地签订，共两份', '对外贸易部代表贸易部代表'),
    ('本議定書於一九六六年七月四日在甲地签订', '政府六表政府六表'),
])
@pytest.mark.parametrize('opening', ['双方同意如下。', '第一条\n内容。\n第二条\n生效。'])
def test_paired_official_columns(execution, offices, opening):
    rows = _read(opening + '\n有效期一年。\n' + execution + '\n兩種文本具有同等效力。\n'
                 '中華人民共和國乙方共和國\n' + offices + '\n甲乙\n(金征) (爹征)\n第一號附件\n地名')
    assert [n['kind'] for n, _ in rows[-2:]] == ['furniture', 'annex']
    assert rows[-2][1].startswith(execution)
    assert rows[-3][1].endswith('有效期一年。')


def test_communique_representative_columns():
    rows = _read('建交公报。\n双方相互提供便利。\n中華人民共和國代理常駐乙方常駐\n'
                 '聯合國代表特命全權大使特命全權大使\n甲乙\n(签字) (签字)\n一九七九年六月二十二日于甲地')
    assert rows[-1][0]['kind'] == 'furniture' and rows[-1][1].startswith('中華人民共和國')


def test_representative_duties_not_execution():
    rows = _read('第一条\n内容。\n第二条\n双方政府代表负责执行。\n政府代表政府代表\n甲乙\n(说明) (备注)')
    assert rows[-1][0]['kind'] == 'provision'


def test_execution_precedes_paired_signing():
    rows = _read('第一条\n事项。\n第二条\n生效。\n” .本協定於一九九一年十一月七日在甲地簽訂,一式兩份,每-\n'
                 '份均用中文和越文寫成,兩種文本同等作準。\n中华人民共和国政府乙方政府\n'
                 '全权代表全权代表\n甲乙\n(簽字) (签字)》')
    assert rows[-2][1].endswith('生效。')
    assert rows[-1][0]['kind'] == 'furniture' and rows[-1][1].startswith('” .本協定')
