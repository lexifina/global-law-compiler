"""IN (FX6): running heads, page numbers, footnote numbers and margin letters of the reported text are furniture;
footnotes are pieces of their own; wrapped bare numbers continue the sentence; judgment/order headings stand alone."""
from compiler.frontends.courts import adapter, ident


def nodes(tmp_path, text):
    out = {}
    row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
    raw = ('# Supreme Court of India, CIVIL APPEAL No. 1/2019, 2019-10-15\n\n' + text).encode()
    adapter.emit(out, 'in-sc', row, 'doc.txt', raw, ident.Minter(str(tmp_path / 'r')), 'test')
    return [(n['kind'], n.get('label_raw'), raw[a:b].decode()) for n in out['node'] if n['segments'][0][1] > 0
            for _, a, b, *_ in n['segments']]


BODY = ('CIVIL APPELLATE JURISDICTION : Civil Appeal No. 1 of 2019.\nA. Advocate for the Appellant.\n'
        'The Judgment of the Court was delivered by\nUDAY UMESH LALIT, J.\n1. Leave granted.\n')


def test_running_head_and_footnotes(tmp_path):
    text = BODY + ('2. The driver of the vehicle tried to\n1\n (2017) 16 SCC 680\n2\n (2019) 5 SCC 554\n'
                   'STATE OF PUNJAB v. BALJINDER SINGH & ANR.\n[UDAY UMESH LALIT, J.]\n\nreverse the vehicle.\n')
    got = nodes(tmp_path, text)
    paras = [s for k, _, s in got if k == 'paragraph']
    assert not any('BALJINDER' in s or 'LALIT, J.]' in s or '\n1\n' in s for s in paras)
    assert ('furniture', None, 'STATE OF PUNJAB v. BALJINDER SINGH & ANR.') in got
    assert ('furniture', None, '[UDAY UMESH LALIT, J.]') in got
    assert ('paragraph', None, '(2017) 16 SCC 680') in got
    assert ('paragraph', '2.', '2. The driver of the vehicle tried to') in got
    assert ('paragraph', None, 'reverse the vehicle.') in got


def test_scr_head_and_page_number(tmp_path):
    text = BODY + ('2. It may take various considerations into account.\n29\nBut to advise the Government\n'
                   '2 S.C.R. SUPREME COURT REPORTS 575\nis another matter.\n')
    got = nodes(tmp_path, text)
    assert ('furniture', None, '29') in got
    assert ('furniture', None, '2 S.C.R. SUPREME COURT REPORTS 575') in got
    assert not any('SUPREME COURT REPORTS' in s for k, _, s in got if k == 'paragraph')


def test_wrapped_bare_number_continues(tmp_path):
    got = nodes(tmp_path, BODY + '2. The respondents 1 and\n2 preferred an appeal under para\n115 of the Regulations.\n')
    assert [m for k, m, _ in got if k == 'paragraph' and m] == ['1.', '2.']


def test_order_heading_alone(tmp_path):
    got = nodes(tmp_path, BODY + '2. The appeals are allowed.\nORDER\nB For reasons given by us the appeal is allowed.\n')
    assert ('heading', None, 'ORDER') in got


def test_margin_letter_before_delivery_line(tmp_path):
    text = ('CIVIL APPELLATE JURISDICTION : Civil Appeal No. 1 of 2019.\nS. Basu for the respondent.\n'
            'D The Judgment of the Court was delivered by\nUDAY UMESH LALIT, J.\n1. Leave granted.\n')
    got = nodes(tmp_path, text)
    assert ('furniture', None, 'D') in got
    assert not any(s.endswith('\nD') for k, _, s in got if k == 'paragraph')


def test_judgment_heading_before_author(tmp_path):
    text = ('CIVIL APPELLATE JURISDICTION : Civil Appeal No. 1 of 2019.\nA. Advocate for the Appellant.\n'
            'Judgment / Order of the Supreme Court\nJudgment\nSatish Chandra Sharma, J.\n1. This is a batch of appeals.\n')
    got = nodes(tmp_path, text)
    assert any(k == 'reasoning' and s.startswith('Judgment\nSatish') for k, _, s in got)


def test_paren_number_wrapped_continues(tmp_path):
    got = nodes(tmp_path, BODY + '2. The authority under sub-section\n(2) of section 55 may refuse it.\n')
    assert [m for k, m, _ in got if k == 'paragraph' and m] == ['1.', '2.']


def test_concluding_sentence_opens_paragraph(tmp_path):
    got = nodes(tmp_path, BODY + '2. The view of the High Court is wrong.\nFor these reasons, the appeal is allowed.\n')
    assert ('paragraph', None, 'For these reasons, the appeal is allowed.') in got


def test_ipc_wrapped_is_no_roman_heading(tmp_path):
    got = nodes(tmp_path, BODY + '2. He was convicted under Section 201\nI. P. C. and sentenced to three years.\n')
    assert [m for k, m, _ in got if k == 'paragraph' and m] == ['1.', '2.']


def test_old_report_case_head(tmp_path):
    text = BODY + "2. The question is which of\n'\nSAWAL DAS v. BIHAR (Beg, J.) 609'\nthem committed the acts.\n(1) S.C.R.. SUPR.EME COURT REPORTS 589\nso it stands.\n"
    got = nodes(tmp_path, text)
    assert ('furniture', None, "SAWAL DAS v. BIHAR (Beg, J.) 609'") in got
    assert ('furniture', None, '(1) S.C.R.. SUPR.EME COURT REPORTS 589') in got


def test_escr_2023_running_head_and_footnote(tmp_path):
    head = 'Indian Railways v. West Bengal State Electricity Distribution\nCompany Limited & Ors\n'
    text = (BODY + '2. The railways carried out activities in connection with\n2 (2012) 3 SCC 329\n\n' + head +
            'the working of the railways.\n3. The Appellant approached the commission.\n\n' + head + '4. The end.\n')
    got = nodes(tmp_path, text)
    assert ('furniture', None, 'Indian Railways v. West Bengal State Electricity Distribution') in got
    assert ('furniture', None, 'Company Limited & Ors') in got
    assert ('paragraph', None, '2 (2012) 3 SCC 329') in got
    assert [m for k, m, _ in got if k == 'paragraph' and m] == ['1.', '2.', '3.', '4.']


def test_escr_2023_title_with_v_on_second_line(tmp_path):
    head = 'Greater Mohali Area Development Authority (GMADA) Through Its\nEstate Officer (H) v. Anupam Garg Etc.\n'
    text = (BODY + '2. The scheme was launched in\n5 (2012) 2 SCC 505\n\n' + head + '2012 for flats.\n3. Then.\n\n' + head + '4. End.\n')
    got = nodes(tmp_path, text)
    assert ('furniture', None, 'Greater Mohali Area Development Authority (GMADA) Through Its') in got
    assert ('furniture', None, 'Estate Officer (H) v. Anupam Garg Etc.') in got


def test_two_line_caps_head_with_junk(tmp_path):
    text = (BODY + '2. The commissioner submitted its\nUMA MAHESH BANDEKAR v. VIVEK SADANAND\nMARATHE .\n\nreport.\n'
            '3. Then.\nUMA MAHESH BANDEKAR v. VIVEK SADANAND\nMARATHE [M.R. SHAH, J.] .\n\nIt was so.\n'
            '4. Again.\nUMA MAHESH BANDEKAR v. VIVEK SADANAND\nMARATHE .\n\nEnd.\n')
    got = nodes(tmp_path, text)
    assert not any('MARATHE' in s for k, _, s in got if k == 'paragraph')


def test_judge_bracket_variants(tmp_path):
    text = (BODY + '2. One.\nM/S. SEASHELLS BEACH RESORT v. STATE OF GOA\nSEASHELLS BEACH RESORT & ORS.\n'
            'ORS. [DEEPAK VERMA, J.]\n\nwent on.\n3. Two.\nM/S. SEASHELLS BEACH RESORT v. STATE OF GOA\n'
            'SEASHELLS BEACH RESORT & ORS.\n. [ADARSH KUMAR GOEL, J.)\n\nand so on.\n')
    got = nodes(tmp_path, text)
    assert not any('SEASHELLS' in s or 'J.]' in s or 'J.)' in s for k, _, s in got if k == 'paragraph')


def test_caps_head_with_page_number(tmp_path):
    text = (BODY + '2. The Administration may, if it considers\n\nUNION TERRITORY OF LAKSHADWEEP & ORS. v. 1113\n'
            'SEASHELLS BEACH RESORT & ORS.\n· necessary, take help.\n3. More.\n\nUNION TERRITORY OF LAKSHADWEEP & ORS. v. 1115\n'
            'SEASHELLS BEACH RESORT & ORS.\nand so on.\n4. The purpose\nTELANGANA STATE SOUTHERN POWER DISTRIBUTION COMPANY\n'
            'LIMITED v. M/S SRIGDHAA BEVERAGES [SANJIV KHANNA, J.]\nis served.\n')
    got = nodes(tmp_path, text)
    assert not any('SEASHELLS' in s or 'LAKSHADWEEP' in s or 'TELANGANA' in s for k, _, s in got if k == 'paragraph')


def test_ocr_scr_heads_and_bullets(tmp_path):
    text = (BODY + '2. It is in respect\n•\n•\n1198 Sl!PREME COURT REPORTS [1953]\nof the offence.\n'
            '3. More text\n\\\n•\nS.C.R. SUPREME COUitT REPOitTS 1203\nfollows here.\n')
    got = nodes(tmp_path, text)
    assert not any('REPOR' in s or s.strip() in ('•', '\\') for k, _, s in got if k == 'paragraph')


def test_ocr_bracket_head(tmp_path):
    got = nodes(tmp_path, BODY + '2. He was charged\nBHACiWAN SWAROOPv. STATE [KllLDIP SINGH, J.[ 471\nunder 307.\n')
    assert ('furniture', None, 'BHACiWAN SWAROOPv. STATE [KllLDIP SINGH, J.[ 471') in got


def test_more_ocr_heads(tmp_path):
    text = (BODY + '2. A suit asking for a perpetual injunction\nc\nDIVISIONAL FOREST OFFICER l\'. DAUT (Sikri, ]. ) 115\n'
            'to it.\n3. Under s. 11\nI I 6 SUPRBIE COURT HEPORTS [1968] 2 S.C\'.R.\nof the Act.\n'
            '4. For the appellant\nGREAVES COTTON LIMITED v. UNITED MACHINERY AND 195\nAPPLIANCES\nGuru Krishna, Adv.\n')
    got = nodes(tmp_path, text)
    paras = [s for k, _, s in got if k == 'paragraph']
    assert not any('DAUT' in s or 'HEPORTS' in s or 'APPLIANCES' in s or s.strip() == 'c' for s in paras)


def test_one_line_footnotes(tmp_path):
    text = (BODY + '2. The endeavour must be to read them together.\n9 (2009) 4 SCC 94\n10 2024 SCC OnLine Del 5087\n'
            'and so the Act takes in its fold\n4 For short, “PWD”\nprivate bodies.\n'
            '3. It was held in Venkataraman v. The State\n[1958] SCR 1040, that the contention fails.\n')
    got = nodes(tmp_path, text)
    assert ('paragraph', None, '9 (2009) 4 SCC 94') in got
    assert ('paragraph', None, '10 2024 SCC OnLine Del 5087') in got
    assert ('paragraph', None, '4 For short, “PWD”') in got
    assert [m for k, m, _ in got if k == 'paragraph' and m] == ['1.', '2.', '3.']
    assert any(s.startswith('3. It was held') and '[1958] SCR 1040' in s for k, _, s in got)


def test_short_form_footnotes_above_head(tmp_path):
    text = (BODY + '2. The petition was admitted by the\n7 “NCLT’’/‘‘Adjudicating Authority’’\n8 “IBC’’\n'
            'ANJALI RATHI AND OTHERS v. TODAY HOMES\n[SANJIV KHANNA, J.]\n\ntribunal on that day.\n')
    got = nodes(tmp_path, text)
    assert ('paragraph', None, '8 “IBC’’') in got
    assert ('paragraph', None, '7 “NCLT’’/‘‘Adjudicating Authority’’') in got
    assert [m for k, m, _ in got if k == 'paragraph' and m] == ['1.', '2.']


import pytest


@pytest.mark.parametrize("line", ["The Judgment of the, Court was delivered by\nBHAGWATI, J.-These appeals are allowed.",
                                  "The judgment of the Court\nwas delivered by\nMAHAJAN J.-These applications fail.",
                                  "The Juctgment of the Court was delivered by\nA.K. SIKRI, J. 1. Leave granted.",
                                  "The following Judgments w~re delivered\nKRISHNA IYER, J.-We agree.",
                                  "DALVEER BHANDARI, J. 1. This appeal is directed against the judgment."])
def test_reasoning_opener_variants(tmp_path, line):
    text = "CIVIL APPELLATE JURISDICTION : Civil Appeal No. 1 of 2019.\nA. Advocate for the Appellant.\n" + line + "\n2. More.\n"
    got = nodes(tmp_path, text)
    assert any(k == "reasoning" for k, _, _ in got)


def test_high_court_delivery_is_no_opener(tmp_path):
    text = ("CIVIL APPELLATE JURISDICTION : Civil Appeal No. 1 of 2019.\nThe judgment of the High Court was delivered on 5.5.2005.\n"
            "A. Advocate for the Appellant.\n")
    got = nodes(tmp_path, text)
    assert not any(k == "reasoning" for k, _, _ in got)


@pytest.mark.parametrize("line", ["The Judgment.of the Court.was delivered by .\nS.B. SINHA, J. These appeals fail.",
                                  "The Judgment the Court was delivered by\nSHARMA, J. The appeal fails.",
                                  "The J udgment ohhe Court was delivered by\nAGRAWAL, J. This appeal.",
                                  "The Judgment for the Court was delivered by H\nGOKHALE J. These petitions.",
                                  "The following Opinions of the Court were delivered : C\nWhile concluding the opinion.",
                                  "Judgment / Order of the Supreme Court\nOrder\n1. Delay condoned."])
def test_reasoning_opener_more_variants(tmp_path, line):
    text = "CIVIL APPELLATE JURISDICTION : Civil Appeal No. 1 of 2019.\nA. Advocate for the Appellant.\n" + line + "\n2. More.\n"
    assert any(k == "reasoning" for k, _, _ in nodes(tmp_path, text))
