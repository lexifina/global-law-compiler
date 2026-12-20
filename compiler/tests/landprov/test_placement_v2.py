"""Mechanical boundaries which the file and article splitters cannot infer from paths."""
from _lp_util import build, text, kind
from compiler.frontends.landprov import run


def parse(unit, raw, name="a.md"):
    out = build({name: raw.encode()}, 1, unit=unit)
    v = run.verify_one(out, "test")
    assert v["replay"] == v["validator"] == "pass", v
    return out


def test_supplement_items_and_captions():
    raw = "第１条　本文。\n附　則\n１　本文。\n（期間）\n２　本文。\n附　則（条例第２号）\n１　新。\n２　次。\n別紙様式１（第７条関係）\n様式。"
    out = parse("l:jp-sample", raw)
    assert [n["label_raw"] for n in out["node"] if n.get("label_raw") in ("１", "２")] == ["１", "２"] * 2
    assert any("期間" in text(out, n) for n in kind(out, "heading"))
    assert not any("別紙様式" in text(out, n) for n in kind(out, "provision"))


def test_reference_not_designation():
    out = parse("l:jp-sample", "第百条　本文。\n第百一条　本文。\n附則\n第28条第2項第2号の改正規定は、本文。")
    labs = [n.get("label_raw") for n in kind(out, "provision")]
    assert "第28条" not in labs and "第百条" in labs and "第百一条" in labs


def test_execution_and_multisection():
    raw = "## An Act\n\nFirst part.\n\n## DEPARTMENT\n\nSEC. 2. Text.\n\nSEC. 3. End.\n\nApproved, March 3, 1791."
    out = parse("2:us-sal-split", raw, "heading-00001.md")
    assert any(text(out, n).startswith("Approved") for n in kind(out, "note"))
    assert not any("Approved" in text(out, n) for n in kind(out, "provision"))
    assert len(kind(out, "heading")) == 2
    assert len(kind(out, "provision")) >= 3


def test_publication_after_citation():
    out = parse("2:us-sal-split", "## 16 USC 5504.\n\nBody.\n\nPassed, February 1, 1929.", "text.md")
    assert all(not n.get("label_raw") for n in kind(out, "provision"))
    assert any("Passed," in text(out, n) for n in kind(out, "note"))


def test_cites_and_contents_are_not_sections():
    raw = ('## Table of Contents.—\n\nSec. 1. One. Sec. 2. Two.\n\n## Title\n\n'
           'Section 161k. of the law is amended.\nSEC. 4. Text.')
    out = parse('2:us-sal-split', raw, 'heading-00001.md')
    assert [n.get('label_raw') for n in kind(out, 'provision') if n.get('label_raw')] == ['SEC. 4.']
    assert any('Sec. 2.' in text(out, n) for n in kind(out, 'note'))


def test_opening_and_inline_endorsement():
    raw = ('## An Act\n\nto amend the law.\n\nAug. 8, 1846.\n\nBe it enacted by Congress, '
           'That “A” stands, Approved September 26, 1950.')
    out = parse('2:us-sal-split', raw, 'text.md')
    assert [text(out, n) for n in kind(out, 'provision')] == ['Be it enacted by Congress, That “A” stands,']
    assert any(text(out, n) == 'Approved September 26, 1950.' for n in kind(out, 'note'))


def test_hyphenated_section_and_division():
    raw = '§ 1 Text\n§ 4 in seiner Fassung.\nVI. Steuern und Gebühren\n§ 54 In-Kraft-Treten\nText.'
    out = parse('l:de-example', raw)
    assert [n.get('label_raw') for n in kind(out, 'provision')] == ['§ 1', '§ 54']
    assert 'VI. Steuern und Gebühren' in [text(out, n) for n in kind(out, 'heading')]


def test_promulgated_text_in_quotes():
    raw = ('### LEY\n"La Honorable\n###### Artículo 1.\nTexto.\nTRANSITORIOS:\n'
           '###### ARTICULO PRIMERO.\nAplica."\nP.O. 18 DE MAYO DE 2010.\nÚNICO. Otro.')
    out = parse('s:mx-example', raw, 'scjn-3.md')
    assert [n.get('label_raw') for n in kind(out, 'provision')] == [
        'Artículo 1.', 'ARTICULO PRIMERO.', 'ÚNICO.']
    assert 'P.O. 18 DE MAYO DE 2010.' in [text(out, n) for n in kind(out, 'note')]


def test_member_boundaries_restart_byte_offsets():
    for unit, prefix, raw in [
        ('2:us-sal-split', 'heading-', '## Title\n\nBody.\n\nApproved, May 2, 1909.'),
        ('s:mx-example', 'scjn-', '---\nx: a\n---\n## CAPÍTULO I\n###### Artículo 1.\nTexto.\nDado en la ciudad.'),
    ]:
        out = build({f'{prefix}{i:05d}.md': (raw + '\n' * i).encode() for i in (1, 2)}, 2, unit=unit)
        v = run.verify_one(out, 'test')
        assert v['replay'] == v['validator'] == 'pass', v


def test_dated_supplementary_excerpt_without_prefix():
    s = ('---\ntitle: 条例\n---\n条例\n第1条 文。\n第2条 文。\n附則(昭和44年6月27日規則第40号)\n'
         '1 施行。\n2 文。\n(昭和45年7月6日規則第37号)抄\n(割合)\n第22条 第1条の規定による。\n附則\n施行。')
    tree = build({'law.md': s.encode()}, 0, 'law.md', unit='l:jp-example')
    assert any(p.get('label_raw') == '第22条' for p in kind(tree, 'provision'))
    assert not any('抄' in text(tree, p) for p in kind(tree, 'provision'))


def test_supplementary_excerpt_with_printed_title_or_kanji_date():
    for header in ('（昭和四十五年十月七日条例第五十五号抄）',
                   '○割合に関する条例(抄)\n昭和45年7月14日\n条例第16号'):
        raw = f'第１条　文。\n附則（条例第２号）\n１　施行。\n２　文。\n{header}\n（割合）\n第十四条 本文。\n附則\n施行。'
        out = parse('l:jp-sample', raw)
        assert any(n.get('label_raw') == '第十四条' for n in kind(out, 'provision'))
        assert not any('抄' in text(out, n) for n in kind(out, 'provision'))


def test_supplement_salary_switch_table():
    raw = ('第1条　本文。\n附則\n5　文。\n6　前3項の規定による。\n附則別表第1(附則第2項関係)\n'
           '旧級\n新級\n附則別表第2(附則第3項関係)\n旧号給\n経過期間\n7\n8\n9\n3月未満')
    out = parse('l:jp-sample', raw)
    assert [n.get('label_raw') for n in kind(out, 'provision')] == ['第1条', '5', '6']
    assert [n.get('label_raw') for n in kind(out, 'annex')] == ['附則別表第1', '附則別表第2']
    assert any('3月未満' in text(out, n) for n in kind(out, 'note'))


def test_numeric_grid_alone_not_a_sequence_of_printed_paragraphs():
    out = parse('l:jp-sample', '第1条　本文。\n附則\n施行期日\n旧号給\n97\n85\n24\n3月未満')
    assert not any((n.get('label_raw') or '').isdigit() for n in kind(out, 'provision'))


def test_extract_can_skip_paragraph_numbers():
    raw = ('第１条　本文。\n附則（条例第１号）抄\n１　公布の日から施行する。\n'
           '（経過措置）\n４　本文。\n５　本文。\n12 この条例の規定による。\n'
           '附則\n1　施行する。\n２から４まで （省略）\n５ この条例施行の際に適用する。')
    out = parse('l:jp-sample', raw)
    assert [p.get('label_raw') for p in kind(out, 'provision')] == ['第１条', '１', '４', '５', '12', '1', '５']
    assert '（経過措置）' in [text(out, h) for h in kind(out, 'heading')]


def test_amendment_with_numbered_fee_text_is_not_an_extract_series():
    raw = ('第１条　本文。\n附則\n７　次のように改正する。\n第９号から第１１号までを次のように改める。\n'
           '9 調理の許可申請手数料\n10 販売業許可申請手数料\n11 営業申請手数料\n'
           '（経過措置）\n13　この条例は、公布の日から施行する。')
    out = parse('l:jp-sample', raw)
    assert [p.get('label_raw') for p in kind(out, 'provision')] == ['第１条', '７', '13']


def test_empty_member_does_not_select_profile(tmp_path):
    from hashlib import sha256
    empty, doc = (sha256(b).hexdigest() for b in (b'', b'doc'))
    path = tmp_path / 'map.tsv'
    path.write_text(f'{empty}\t0\tmissing\n{doc}\t3\tvalid\n')
    assert run.tax_profiles(path) == {doc: 'valid'}


def test_named_attachments_end_the_supplement():
    raw = ('第1条　本文。\n附則\n1　施行する。\n別紙(第8条関係)\n助成条件\n第1　取消し\n'
           '1　事項。\n2　要件。\n別表第2(第7条関係)　特別地域許可基準\n1　簡易広告物\n'
           '（別表第３）（第８条関係）\n１ 月額で支給する報酬')
    out = parse('l:jp-sample', raw)
    assert [p.get('label_raw') for p in kind(out, 'provision')] == ['第1条', '1']
    assert [p.get('label_raw') for p in kind(out, 'annex')] == ['別紙', '別表第2', '別表第３']


def test_omission_and_quoted_insertion():
    raw = ('第１条　本文。\n附則\n４ 改正〔省略〕\n５及び６ 省略\n７ 本文の一部改正〔省略〕\n'
           '８ 一部を次のように改正する。\n別表の項に次の1号を加える。\n14　字句。\n'
           '10 切替日から第3条の規定による「\n文言」')
    out = parse('l:jp-sample', raw)
    assert [p.get('label_raw') for p in kind(out, 'provision')] == ['第１条', '４', '７', '８', '10']


def test_wrapped_switch_tables_end_supplement():
    raw = ('第１条　本文。\n附則\n３　最終項。\n（附則別表第３―１） （附則第２項関係）\n旧級\n新級\n'
           '（附則別表） 特定号俸職員の号俸の切替表\n１　医療職給料表\n２　１以外の職員\n'
           '付則別表第1 職務の等級の切替表\n旧級\n付則別記様式(付則第2項関係)\n略')
    out = parse('l:jp-sample', raw)
    assert [text(out, n) for n in kind(out, 'provision')] == ['第１条　本文。', '３　最終項。']
    assert [n.get('label_raw') for n in kind(out, 'annex')] == [
        '附則別表第３―１', '附則別表', '付則別表第1', '付則別記様式']


def test_named_and_wrapped_form_variants():
    raw = ('第1条 本文。\n附則\n１ 施行。\n（別表）（第２条関係）\n単価\n別表第1(第2条関係)新・生活様式対応\n'
           '対象\n(様式第1号)\n別紙様式第2号(その1)\n別記様式第３号［省略］\n様式4(職員)(第2条関係)\n'
           '様式第5号　入居許可通知書(第9条関係)\n様式　略\n別紙1(第4条関係)　略')
    out = parse('l:jp-sample', raw)
    assert [n.get('label_raw') for n in kind(out, 'annex')] == [
        '別表', '別表第1', '様式第1号', '別紙様式第2号', '別記様式第３号', '様式4', '様式第5号', '様式', '別紙1']


def test_form_captions_and_citations_are_not_attachments():
    raw = ('（様式）\n第1条 本文。\n附則\n１ 一部を改める。\n別表第1(第2条関係)の項を削る。\n'
           '付則別表第1 職務の等級の切替表中\n様式第1号の通知書\n様式番号\n様式名\n２　施行。')
    out = parse('l:jp-sample', raw)
    assert not kind(out, 'annex')
    assert [n.get('label_raw') for n in kind(out, 'provision')] == ['第1条', '１', '２']


def test_form_register_is_a_single_annex():
    raw = ('第1条　本文。\n附則\n１　施行。\n別記様式一覧表\n様式番号\n様式\n別記第1号様式\n通知\n'
           '○様式一覧\n(様式第1号)通知書\n(別紙)特記事項\n(様式第2号)申請書\n別表第1　基準額表\n項目')
    out = parse('l:jp-sample', raw)
    assert [text(out, n) for n in kind(out, 'heading') if '様式' in text(out, n)] == ['別記様式一覧表', '○様式一覧']
    assert len(kind(out, 'annex')) == 3


def test_named_table_and_form_with_restrictions():
    raw = ('第1条　本文。\n附則\n１　施行。\n別表(1) 特定の職員の額(第2条関係)\n'
           '別記様式1(特定の職員を除く。)(第2条関係)\n附則別表第1及び附則別表第2　削除\n(別紙様式)\n画像')
    out = parse('l:jp-sample', raw)
    assert [text(out, n) for n in kind(out, 'provision')] == ['第1条　本文。', '１　施行。']
    assert len(kind(out, 'annex')) == 4


def test_number_before_type_and_diagram():
    raw = ('第1条　本文。\n附則\n１　別記第1号様式の一部を改める。\n別記第1号様式中「甲」を「乙」に改める。\n'
           '別記第1号様式(第3条関係)\n別記第1号様式の2(第3条関係)\n別図第1(第2条関係)\n'
           '第2号様式(第3条関係)(規格A4)\n別記第3(第4条関係)　記章')
    out = parse('l:jp-sample', raw)
    assert [n.get('label_raw') for n in kind(out, 'annex')] == [
        '別記第1号様式', '別記第1号様式の2', '別図第1', '第2号様式', '別記第3']


def test_form_leaves_after_a_register():
    raw = ('第1条　本文。\n附則\n１　施行。\n別表第1(第2条関係)\n様式番号\n名称\n様式第1号\n通知書\n様式第2号\n許可書\n'
           '様式第1号(第2条関係)\n画像\n様式第2号(第3条関係)\n画像\n別記様式一覧表\n別記第1号様式\n許可書\n'
           '(別記第1号様式)\n(一部改正)\n画像\n様式目次\n別記様式第1号\n別記様式第1号\n画像')
    out = parse('l:jp-sample', raw)
    assert [text(out, n) for n in kind(out, 'heading') if '様式' in text(out, n)] == [
        '様式第1号(第2条関係)', '様式第2号(第3条関係)', '別記様式一覧表', '(別記第1号様式)', '様式目次', '別記様式第1号']


def test_numbered_return_to_supplement_after_embedded_grid():
    raw = ("第１条　本文。\n附 則（条例第５号）\n８ 本文。\n９ 本文。\n（附則別表第６）\n"
           "区分\n２\n６０\n（人事条例の一部改正）\n10 人事条例の一部を次のように改正する。\n"
           "第５条第２項を次のように改める。\n２ 本文。\n１１ 本文。\n（附則別表）\n３\n６０\n")
    out = parse('l:jp-example', raw)
    pts = kind(out, 'provision')
    assert [n.get('label_raw') for n in pts] == ['第１条', '８', '９', '10', '１１']
    assert pts[3]['parent_key'] == pts[2]['parent_key']
    assert '２ 本文' in text(out, pts[3])
    assert [n.get('label_raw') for n in kind(out, 'annex')] == ['附則別表第６', '附則別表']
    assert all('人事条例' not in text(out, n) for n in kind(out, 'annex'))


def test_numbered_rows_continue_in_annex_without_return_evidence():
    raw = ("第１条 本文。\n附則\n１ 本文。\n附則別表第１\n区分\n（備考）\n２ 本文。\n"
           "（試験条例の一部改正）\n１ 試験条例の一部を次のように改正する。\n"
           "別紙\n（試験条例の一部改正）\n３ 試験条例の一部を次のように改正する。\n")
    out = parse('l:jp-example', raw)
    assert [n.get('label_raw') for n in kind(out, 'provision')] == ['第１条', '１']


def test_nested_article_designations_and_reference_chains():
    raw = ('## 第11条の2\n第11条の2　本文。\n（特例）\n\n## 第11条の2の2\n\n第11条の2の2　本文。\n'
           '第11条の2の3第2項の規定による。\n第11条の2の3の規定による。\n'
           '第11条の２の二の３　本文。\n第１１条の３　本文。\n第12条　本文。')
    for unit in ['l:jp-example', 's:jp-example', '2:jp-example']:
        out = parse(unit, raw)
        pts = kind(out, 'provision')
        assert [n.get('label_raw') for n in pts] == ['第11条の2', '第11条の2の2', '第11条の２の二の３',
                                                      '第１１条の３', '第12条']
        assert '11-2-2-3' in pts[2]['ext']['provision_candidate']
        assert any('特例' in text(out, n) and n['parent_key'] == pts[1]['node_key'] for n in kind(out, 'heading'))


def test_replacement_table_rows_are_not_articles():
    raw = ('第１条　本文。\n附則\n## 第4条\n第4条　次の表の左欄に掲げる規定中、同表の中欄の字句は、同表の右欄に掲げる字句とする。\n'
           '## 第9条の2\n第9条の2第2項\n3万円\n3万円を超えない範囲内で規則で定める額\n'
           '## 第9条の3\n第9条の3第2項\n100分の20\n100分の20を超えない範囲内で規則で定める割合\n'
           '（規則への委任）\n## 第5条\n第5条　附則の規定。\n第６条第１号被保険者は、本文。')
    out = parse('l:jp-example', raw)
    pts = kind(out, 'provision')
    assert [n.get('label_raw') for n in pts] == ['第１条', '第4条', '第5条', '第６条']
    assert '100分の20' in text(out, pts[1])


def test_replacement_grid_and_return_without_caption():
    raw = ('第１条 目的。\n## 第２条\n第２条　次の表の左欄について同表の中欄に掲げる字句は、同表の右欄に掲げる字句にそれぞれ読み替えるものとする。\n'
           '## 第34条の２\n第34条の２　同条第１項及び第３項から第９項まで　同条第１項\n同条第２項\n'
           '## 第34条\n第34条から第34条の５まで　第34条、同条第２項\n'
           '## 第３条\n第３条　本文。\n第４条から第６条まで　削除\n第７条　本文。')
    out = parse('s:jp-example', raw)
    assert [n.get('label_raw') for n in kind(out, 'provision')] == ['第１条', '第２条', '第３条', '第４条', '第７条']


def test_amendment_targets_under_supplementary_articles():
    raw = ('第1条　本文。\n附則\n' + ''.join(
        '（条例の一部改正）\n## 第%s条\n条例の一部を次のように改正する。\n## 第%s条\n%s\n' % (i, j, body)
        for i, j, body in [(3, 5, '第３項中「甲」を「乙」に改める。'), (4, 7, '第２号エを次のように改める。\nエ　本文。'),
                           (5, 11, '中「甲」を「乙」に改める。'), (6, 53, 'の次に次の１条を加える。\n## 第54条\n本文。')])
           + '（施行期日）\n## 第７条\n本文。\n附則\n第１条　本文。')
    out = parse('2:jp-example', raw)
    pts = kind(out, 'provision')
    assert [n.get('label_raw') for n in pts] == ['第1条', '第3条', '第4条', '第5条', '第6条', '第７条', '第１条']
    assert '第54条' in text(out, pts[4])


def test_sentence_after_grid_with_embedded_space_in_table_reference():
    raw = ('第10条　本文。\n## 第11条\n\n次の表の左欄に掲げる課の課長は、当該中欄に掲げる課等に係る事務のうち、同表の右欄に掲げる事務について専決権限を有するものとする。\n'
           '予防課\n警防課\n1　事務\n## 第12条\n\n次に掲げる施設長は、別表第1の8　収入の表及び別表第1の9　支出の表にかかわらず、権限を有しないものとする。\n'
           '（見出し）\n第13条　本文。')
    out = parse('l:jp-example', raw)
    assert [n.get('label_raw') for n in kind(out, 'provision')] == ['第10条', '第11条', '第12条', '第13条']


def test_grid_sentence_in_parallel_columns():
    raw = ('第１条　本文。\n第２条　次の表の左欄に掲げる規定中、同表の中欄の字句は、同表の右欄に掲げる字句とする。\n'
           '## 第４条\n第４条　許可を要する。　許可を要しない。\n第３条　本文。')
    out = parse('l:jp-example', raw)
    assert [n.get('label_raw') for n in kind(out, 'provision')] == ['第１条', '第２条', '第３条']
