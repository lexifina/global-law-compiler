"""Reiki article, supplementary paragraph and form boundaries in whole instruments."""
import pytest
from compiler.tests.landprov._lp_util import build, kind, text


def instrument(s):
    return build({'law.md': ('---\ntitle: 条例\n---\n条例\n' + s).encode()}, 0, 'law.md', unit='l:jp-example')


@pytest.mark.parametrize('opening', ['1　この', '１ この', '１この'])
def test_printed_paragraphs(opening):
    tree = instrument('第1条　文。\n第2条　文。\n附則\n（施行期日）\n' + opening +
                      '条例は、公布の日から施行する。\n２　経過。\n（給与の内払）\n３　給与。')
    tail = kind(tree, 'provision')[2:]
    assert [p.get('label_raw') for p in tail] == [opening[0], '２', '３']
    assert text(tree, tail[-1]).startswith('（給与の内払）')
    assert tail[-1]['ext']['provision_candidate'].endswith('/pt:3')


def test_amendment_reference_not_address():
    tree = instrument('第1条　文。\n第2条　文。\n付則(令和2年2月3日訓令第9号)\n第28条第2項第2号の改正規定は、施行する。')
    assert not kind(tree, 'provision')[-1].get('label_raw')


def test_forms_after_single_article():
    tree = instrument('第１条　文。\n別表２　職印中「旧」を「新」に改める。\n附則\n文。\n' +
                      '\n'.join('別紙様式' + n + '（第７条関係）\n文。' for n in '１２３４５６'))
    assert len(kind(tree, 'annex')) == 6
    assert '別表２' in text(tree, kind(tree, 'provision')[0])


def test_amount_not_paragraph():
    tree = instrument('１　最初。\n２　次。\n附 則\n施行。\n別表第一\n六二、四〇〇\n七三、五〇〇')
    assert [n.get('label_raw') for n in kind(tree, 'provision')] == ['１', '２', None]
    assert len(kind(tree, 'annex')) == 1


def test_hundreds_and_subsections():
    tree = instrument('第九十九条　文。\n第２款　手続\n第百条　文。\n第百一条の二　文。')
    assert [p.get('label_raw') for p in kind(tree, 'provision')] == ['第九十九条', '第百条', '第百一条の二']
    assert len(kind(tree, 'division')) == 1


def test_numbered_clauses_precede_amended_article_text():
    tree = instrument('第１条　文。\n附則\n（施行期日）\n１　この規則は、公布の日から施行する。\n'
                      '２　次のように改正する。\n第15条を次のように改める。\n第15条　削除')
    tail = kind(tree, 'provision')[1:]
    assert [n.get('label_raw') for n in tail] == ['１', '２']
    assert '第15条　削除' in text(tree, tail[-1])


def test_nested_citation_in_supplement_heading():
    tree = instrument('第１条　文。\n附則\n文。\n附　則（平成14年３月29日指令（企管）第６号）\n１　この規約は施行する。')
    assert len(kind(tree, 'carried')) == 1
    assert kind(tree, 'provision')[-1]['label_raw'] == '１'


def test_implicit_hundred_and_ten():
    tree = instrument('第百九条　文。\n第百十条　文。\n第百十一条　文。\n第百十一条の二　文。')
    assert [p.get('label_raw') for p in kind(tree, 'provision')] == [
        '第百九条', '第百十条', '第百十一条', '第百十一条の二']


def test_agreement_after_transitional_paragraphs():
    tree = instrument('第１条　文。\n附則\n１　文。\n２　文。\n業務委託に関する付属協定書\n甲と乙は、協定する。\n'
                      '第1条　文。\n第2条　文。\n第3条　文。')
    assert [n.get('label_raw') for n in kind(tree, 'provision')] == [
        '第１条', '１', '２', '第1条', '第2条', '第3条']
    assert text(tree, kind(tree, 'provision')[2]).endswith('２　文。')
    assert len(kind(tree, 'annex')) == 1


def test_printed_form_designation():
    tree = instrument('第１条　文。\n附則\n文。\n別紙様式６（第７条関係）\n文。')
    form, = kind(tree, 'annex')
    assert (form.get('label_raw'), form.get('label_source')) == ('別紙様式６', 'text')


@pytest.mark.parametrize('indent', ['　', '　　', '　\n　', '\u00a0'])
def test_unicode_indented_supplement_caption_owns_complete_glyphs(indent):
    cap = '(昭和37年指令地第1516号)'
    tree = instrument('第１条　文。\n附則(昭和37年8月18日)\n' + indent + cap +
                      '　\n1　この規約は、公布の日から施行する。\n2　経過。')
    assert [p['label_raw'] for p in kind(tree, 'provision')[-2:]] == ['1', '2']
    assert cap in [text(tree, n).strip() for n in kind(tree, 'heading')]
    for node in tree['node']:
        text(tree, node)


@pytest.mark.parametrize('rank', ['章', '編'])
@pytest.mark.parametrize('last', ['付則', '附　則', ''])
def test_untitled_range_list_ending_before_repeated_heading(rank, last):
    # A bare 付則 in the table of contents does not open the real supplement.
    data = ('規則を次のように定める。\n規則\n第1章　総則(第1条―第3条)\n第2章　手続(第4条・第5条)\n' +
            last + '\n第1章　総則\n(目的)\n## 第1条\n　文。\n第2条　規定。\n第3条　文。\n'
            '第2章　手続\n第4条　規定。\n第5条　文。\n附則\n１　文。\n２　文。').replace('章', rank)
    tree = instrument(data)
    notes = kind(tree, 'note', 'contents_list')
    assert len(notes) == 1
    assert text(tree, notes[0]).startswith('第1' + rank)
    assert text(tree, notes[0]).strip().endswith(last or '第5条)')
    assert [n.get('label_raw') for n in kind(tree, 'provision')] == [
        '第1条', '第2条', '第3条', '第4条', '第5条', '１', '２']


def test_no_implied_list_across_body_text():
    tree = instrument('第1章　総則(第1条―第3条)\n第1条　規定。\n第2章　手続\n第2条　文。\n'
                      '附則\n第1章　総則\n第1条　規定。')
    assert not kind(tree, 'note', 'contents_list')
    assert [n.get('label_raw') for n in kind(tree, 'provision')] == ['第1条', '第2条', '第1条']
