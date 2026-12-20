"""An attached enactment, a dated source extract and quoted replacement text."""
from _lp_util import build, kind, text


def parse(ending):
    body = ('---\ntitle: 条例\n---\n条例\n第1条 文。\n第2条 文。\n附則(昭和44年6月27日条例第40号)\n'
            '1 施行。\n2 文。\n' + ending)
    return build({'law.md': body.encode()}, 0, 'law.md', unit='l:jp-example')


def test_separate_enactment_with_date_and_number():
    t = parse('――――――――――\n○割合に関する条例(抄)\n昭和45年7月14日\n条例第16号\n第6条　規定。')
    assert text(t, kind(t, 'provision')[-2]) == '2 文。'
    assert kind(t, 'provision')[-1].get('label_raw') == '第6条'
    assert len(kind(t, 'annex')) == 1
    assert '○割合' in text(t, kind(t, 'annex')[0])
    assert any('条例第16号' in text(t, p) for p in kind(t, 'preamble'))
    assert any('○割合' in text(t, p) for p in kind(t, 'heading'))


def test_kanji_date_with_excerpt_inside_brackets():
    t = parse('（昭和四十五年十月七日条例第五十五号抄）\n（年当たりの割合）\n第十四条 規定。')
    assert len(kind(t, 'carried')) == 2
    assert kind(t, 'provision')[-1].get('label_raw') == '第十四条'
    assert not any('抄' in text(t, p) for p in kind(t, 'provision'))


def test_quoted_replacement_text_stays_in_amending_point():
    t = parse('３ 条例第20条第１項を次のように改める。\n（地域）\n第20条 前条の地域は、別表のとおりとする。\n４ 文。')
    assert [p['label_raw'] for p in kind(t, 'provision')[-2:]] == ['３', '４']
    assert '第20条 前条' in text(t, kind(t, 'provision')[-2])
