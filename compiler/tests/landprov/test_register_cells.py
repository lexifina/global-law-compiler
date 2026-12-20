"""Form references printed in flattened register cells are not attachments."""
import pytest

from _lp_util import build, kind, text
from compiler.frontends.landprov import run


def parse(raw):
    out = build({'a.md': raw.encode()}, 1, unit='l:jp-sample')
    v = run.verify_one(out, 'test')
    assert v['replay'] == v['validator'] == 'pass', v
    return out


@pytest.mark.parametrize('table', [
    '文書の名称\n様式\n通知書\n第1号\n申込書\n第2号',
    '印鑑登録証\n様式第1号\n印鑑登録原票確認票\n様式第2号\n印鑑登録原票確認票\n様式第2号の2',
    '職員\n委任事務表\n区長\n別表第１　１\n保健所長\n別表第１　２\n所長\n別表第２　１',
])
def test_article_includes_tabulated_references(table):
    out = parse(f'第1条　次に掲げるものとする。\n{table}\n（期間）\n第2条　本文。\n附則\n１　本文。')
    assert not kind(out, 'annex')
    assert [n.get('label_raw') for n in kind(out, 'provision')] == ['第1条', '第2条', '１']


def test_numbered_forms_in_table_then_leaves():
    out = parse('第1条　本文。\n附則\n１　本文。\n別表（第1条関係）\n'
                '(1)　納税通知書\n通知書\n別記様式第11号の6の10\n(2)　書類\n証明書\n別記様式第33号の2\n'
                '申立書\n別記様式第33号の2の2\n別記様式第1号（第1条関係）\n画像\n別記様式第2号\n画像')
    assert [text(out, n) for n in kind(out, 'heading') if '様式' in text(out, n)] == [
        '別記様式第1号（第1条関係）', '別記様式第2号']


def test_numbered_forms_with_titles_and_images_are_leaves():
    out = parse('第1条　本文。\n附則\n１　本文。\n様式第1号\n届出書\n画像\n'
                '様式第2号\n申込書\n画像\n様式第3号\n許可書\n画像\n別表第１　基準額\n項目')
    assert len(kind(out, 'annex')) == 4


def test_form_index_before_downloads():
    raw = ('第1条　本文。\n附則\n１　本文。\n別記\n様式第１号\n申込書\n様式第２号\n登録証\n'
           '様式第３号\n出納簿（甲）\n様式第３号\n出納簿（乙）\nfile_download様式第１号（申込書）\n'
           'file_download様式第２号（登録証）\nfile_download様式第３号甲（出納簿）\nfile_download様式第３号乙（出納簿）')
    assert [n.get('label_raw') for n in kind(parse(raw), 'annex')] == [
        '別記', '様式第１号', '様式第２号', '様式第３号甲', '様式第３号乙']


def test_change_history_is_not_a_title_cell():
    out = parse('第1条　本文。\n附則\n１　本文。\n別表\n申込書\n別記様式第1号\n'
                '証明書\n別記様式第2号\n許可書\n別記様式第3号\n別記様式第1号\n(全部改正〔平成1年規則1号〕)\n'
                '様式第2号\n(一部改正〔平成1年規則1号〕)\n様式第3号\n(追加〔平成1年規則1号〕)')
    assert [n.get('label_raw') for n in kind(out, 'annex')] == ['別表', '別記様式第1号', '様式第2号', '様式第3号']


def test_restriction_in_register_description():
    out = parse('第1条　本文。\n附則\n１　本文。\n別表\n'
                '(1)　納税通知書\n通知書\n別記様式第1号\n(2)　第1条(準用する場合を含む。)の書類\n'
                '証明書\n別記様式第2号\n申立書\n別記様式第3号\n別記様式第1号\n画像')
    assert [n.get('label_raw') for n in kind(out, 'annex')] == ['別表', '別記様式第1号']


@pytest.mark.parametrize('table', [
    '文書の種類\n様式\n印鑑登録申請書\n第１号様式\n登録証\n第２号様式\n登録票\n第３号様式及び第３号様式の２',
    '文書の種類\n様式\n印鑑登録申請書\n別記様式第1号\n登録証\n別記様式第6号\n別記様式第6号の2',
    '条項\n提出書類及び添付書類\n様式\n提出部数\n提出期日\n規則第4条の規定\n第1号\n1部\n別に定める。',
    '区分\n様式\n甲\n第8条\n第１号様式',
    '提出書類\n様式\n申請書\n第１号様式',
])
def test_columns_then_article(table):
    out = parse(f'第1条　本文。\n{table}\n（期間）\n第2条　本文。\n様式第1号\n申請書')
    assert [n.get('label_raw') for n in kind(out, 'provision')] == ['第1条', '第2条']
    assert [n.get('label_raw') for n in kind(out, 'annex')] == ['様式第1号']


def test_index_with_deleted_and_joint_rows():
    raw = ('第1条　本文。\n附則\n１　本文。\n別記\n様式第１号\n事務引継書\n様式第２号\n削除\n'
           '様式第３号\n歳入更正票\n様式第４号及び様式第５号\n削除\n様式第６号\n通知書\n'
           'file_download様式第１号（事務引継書）\nfile_download様式第３号（歳入更正票）\n'
           'file_download様式第６号（通知書）')
    assert [n.get('label_raw') for n in kind(parse(raw), 'annex')] == [
        '別記', '様式第１号', '様式第３号', '様式第６号']


def test_image_not_a_column():
    out = parse('第1条　本文。\n別記\n様式第１号\n画像\nfile_download様式第２号（通知書）\n様式\n画像')
    assert [n.get('label_raw') for n in kind(out, 'annex')] == ['別記', '様式第１号', '様式第２号', '様式']
