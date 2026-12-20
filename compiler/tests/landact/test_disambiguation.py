"""Line displays vs references and repeated mastheads."""
from .test_adapter import all_pass, bundle, rec


def read(country, text):
    data = text.encode()
    b, _ = bundle([(rec('order', unit='2:' + country + '-sample'), data)])
    all_pass(b)
    return [n for n in b.rows('node') if n['kind'] == 'provision']


def labels(country, text):
    return [n.get('label_raw') for n in read(country, text)]


IE = ('---\njurisdiction: IE\ntitle: Example Order 2007\n---\n\nStatutory Instruments\n\n'
      'S.I. No. 32 of 2007\n\nExample Order 2007\n\nS.I. No of 2007\n\nExample Order 2007\n\n'
      'In exercise of the powers conferred hereby, I order as follows:\n\n'
      '## 1.\n\n1. This Order may be cited as the Example Order 2007.\n\n## 2.\n\n2. This Order applies today.')


def test_mastheads_are_not_roman_numerals():
    assert labels('ie', IE) == ['1.', '2.']


def test_masthead_guard_does_not_hide_other_sections():
    assert labels('ie', 'S. I. General.\nRules.\nS. II. Final.\nExceptions.') == ['S. I.', 'S. II.']


def test_wrapped_statute_reference():
    intro = 'Pasal 1\nTeks.\nPasal 2\nTeks.\nLAMPIRAN\nJudul\nBAB I\nPENDAHULUAN\n'
    assert labels('id', intro + 'Pasal 32 Undang-Undang Nomor     17 Tahun 2003 tentang hukum.') == ['Pasal 1', 'Pasal 2']
    assert 'Pasal 3' in labels('id', intro + 'Pasal 3\nUndang-Undang Nomor 17 Tahun 2003 tentang hukum.')


def test_broken_display():
    stem = 'Pasal 18\nBadan pertama.\nBAB VIII\nKETENTUAN LAIN-LAIN\nPasa-l 19\nBadan kedua.\n'
    assert labels('id', stem + 'Pasal 20\nTeks.') == ['Pasal 18', 'Pasa-l 19', 'Pasal 20']
    assert 'Pasa-l 19' not in labels('id', stem + 'Pasal 21\nTeks.')


def test_missing_numeral_is_never_supplied():
    p = read('id', 'Pasal 3\nKetentuan.\nBagian Kedua\nTempat Kedudukan\n\nPasal\n\nPerusahaan berkedudukan di Jakarta.\nPasal 5\nKetentuan lain.')
    assert [n.get('label_raw') for n in p] == ['Pasal 3', 'Pasal', 'Pasal 5']
    assert 'art:4' not in str(p[1])
    assert 'Pasal' not in labels('id', 'Pasal 3\nMenurut\nPasal\n3 ayat (1).\nPasal 5\nLainnya.')


TT = ('Legal Supplement Part B—Vol. 1\nLEGAL NOTICE NO. 42\nREPUBLIC OF TRINIDAD AND TOBAGO\n'
      '        REGULATIONS\n MADE BY THE MINISTER UNDER SECTION 123\n'
      '   1. These Regulations may be cited as the Test Regulations.   Citation\n'
      '    2. In these Regulations–                                      Meaning\n'
      '       “place” means a public place.\n'
      'Penalty      3. A breach attracts the fine specified in\n'
      '             Schedule 2.\n'
      'Term         4. These Regulations shall have effect until June.\n\n'
      '          SCHEDULE 2\nAmount of fines\n\n            SCHEDULE 3\nAnother list.')


def test_margin_and_wrapped_penalty():
    b, _ = bundle([(rec('order', unit='2:tt-sample'), TT.encode())])
    all_pass(b)
    assert [(n['kind'], n.get('label_raw')) for n in b.rows('node') if n['kind'] in ('provision', 'annex')] == [
        *[('provision', str(i)+'.') for i in range(1, 5)], ('annex', 'SCHEDULE 2'), ('annex', 'SCHEDULE 3')]


def test_no_run_through_quoted_or_reset_series():
    assert '3.' not in labels('tt', TT.replace('Penalty      3.', 'Penalty      1.'))
    assert '3.' not in labels('tt', TT.replace('a public place.', '“a public place.').replace('June.', 'June.”'))
    assert '3.' not in labels('tt', TT.replace('specified in', 'amount.'))


def test_retrieval_resolution():
    from compiler.frontends.landact.provenance import utc
    t = '2026-12-14T02:00:00.123456789Z'
    assert utc(t) == t
    assert utc(t[:-1]+'0Z') is None


def pieces(unit, text, **kwargs):
    from .test_adapter import adapter
    data = text.encode()
    b, _ = bundle([(rec('order', unit=unit, **kwargs), data)])
    all_pass(b)
    a = adapter.as_text(data)
    return [(n['kind'], a[s:e].decode()) for n in b.rows('node') for _, s, e, *_ in n['segments'][:1]]


def test_same_number_different_chapter():
    text = ('BAB III\nRUANG LINGKUP\n\n## Pasal 3\nTeks.\n\n## Pasal 4\nTeks.\n\n'
            'BAB III\nIMPLEMENTASI SIRA\n\n## Pasal 5\nTeks.\n\n## Pasal 6\nTeks.')
    p = pieces('l:id-sample', text)
    assert [h for k,h in p if k == 'heading'] == ['BAB III\nRUANG LINGKUP', 'BAB III\nIMPLEMENTASI SIRA']
    assert sum(k == 'division' for k,h in p) == 2
    assert sum(k == 'provision' for k,h in p) == 4
    assert all('BAB' not in h for k,h in p if k == 'provision')


def test_adjacent_deleted_and_live_chapters():
    text = ('## 제8조(대상)\n제8조(대상) 본문.\n\n## 제9조(지원)\n\n제9조(지원) 본문. <개정 2019.1.10.>\n\n'
            '제3장 <삭제 2020.7.10.>\n\n제4장 외국인투자기업의 지원\n\n## 제16조(감면)\n제16조(감면) 본문.')
    p = pieces('l:kr-sample', text, line_shim='ko', lang='ko')
    assert [h for k,h in p if k == 'heading'] == ['제3장 <삭제 2020.7.10.>', '제4장 외국인투자기업의 지원']


BR = ('## Art. 4\n\nArt. 4° O Poder poderá efetuar a despesa.\n\n## Art. 47\n\n'
      'Art. 47 Esta Lei entrará em vigor na data de sua publicação.\n\nANEXO I\n\n'
      '## Art. 4\n\nArt. 4°, §§ 1° e 2°, IV, “a” da LRF.\nTabela\n\nANEXO I.2\n\n'
      '## Art. 45\nArt. 45 da LRF\nTabela')


def test_reference_displays_in_fiscal_tables():
    p = pieces('l:br-sample', BR)
    assert sum(k == 'provision' for k,h in p) == 2
    assert sum(h.count('da LRF') for k,h in p if k in ('annex','provision')) == 2
    assert len(labels('br', BR.replace('ANEXO', 'TITULO'))) == 4
    assert len(labels('br', BR.replace('Art. 45 da LRF', 'Art. 45 da LRF passa a vigorar.'))) == 3
