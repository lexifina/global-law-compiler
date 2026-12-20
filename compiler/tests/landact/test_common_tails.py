"""Common boundaries on uninterrupted articles and the last article of a supplement."""
import pytest
from .test_adapter import all_pass, bundle, rec


def parts(body, unit, shim=None):
    raw = ('# T\n\n' + body + '\n').encode()
    b, _ = bundle([(rec('a', unit=unit, line_shim=shim), raw)])
    all_pass(b)
    return [(n['kind'], raw[a:e].decode(), n['parent_key']) for n in b.rows('node')
            for _, a, e, *_ in n['segments']]


@pytest.mark.parametrize('unit,shim,prev,title,nxt', [
    ('2:vn-vbpl-example', None, '## Điều 1. Báo cáo\n\nThực hiện theo quy định tại Điều này.',
     'Chương II\nCHẾ ĐỘ BÁO CÁO ĐỊNH KỲ', '## Điều 2. Các chế độ\n\nThực hiện theo quy định.'),
    ('l:ro-example', None, 'Art. 1. – Se aplică.\nArt. 2. – Se aprobă regulamentul.',
     'CAPITOLUL II. Organizarea generală', 'Art. 3. (1) Organizarea se stabileşte.'),
    ('l:jp-example', 'ja', '（目的）\n第７条 市長が別に定める。',
     '      第３章 本庁', '（内部組織）\n第８条 市長が定める。'),
])
def test_outside_prior_and_next_article(unit, shim, prev, title, nxt):
    p = parts(prev + '\n\n' + title + '\n' + nxt, unit, shim)
    assert [t for k, t, _ in p if k == 'heading' and t == title.strip()] == [title.strip()]
    assert not any(title.strip() in t for k, t, _ in p if k == 'provision')
    if shim == 'ja':
        # The shared splitter has identified the following chapter context.
        assert any(k == 'division' and t.startswith(title.strip()) and t.endswith(nxt) for k, t, _ in p)
        assert [t for k, t, _ in p if k == 'heading' and t.startswith('（')] == ['（目的）', '（内部組織）']


BODY = '## 제1조(목적)\n\n제1조(목적) 이 규칙은 기준을 정한다.'
SUPP = ('\n\n부 칙 〈2021. 11. 5. 규칙 제914호〉\n## 제1조(시행일)\n\n제1조(시행일) 이 규칙은 공포한 날부터 시행한다.'
        '\n\n## 제2조(경과조치)\n\n제2조(경과조치) 규칙을 적용한다.')
FORMS = ['[별지 제1호서식] 신청서', '[별지 제2호서식] 공인대장']


@pytest.mark.parametrize('supp', ['', SUPP])
@pytest.mark.parametrize('forms', [FORMS[:1], FORMS])
def test_form_series(supp, forms):
    p = parts(BODY + supp + '\n\n' + '\n'.join(forms), 'l:kr-example', 'ko')
    attached = [(t, owner) for k, t, owner in p if k == 'annex']
    assert [t for t, _ in attached] == ([supp.strip()] if supp else []) + forms
    assert len({owner for _, owner in attached}) == 1
    assert not any('서식]' in t for k, t, _ in p if k == 'provision')


@pytest.mark.parametrize('tail', ['[별지 제1호서식] 에 따른다.', '다음과 같이 개정한다.\n' + FORMS[0],
                                  '「시행한다.\n' + FORMS[0] + '\n」'])
@pytest.mark.parametrize('supp', ['', SUPP])
def test_reference_amendment_or_quotation(supp, tail):
    p = parts(BODY + supp + '\n' + tail, 'l:kr-example', 'ko')
    assert any(t.endswith(tail) for k, t, _ in p if k == 'provision')
    assert len([k for k, *_ in p if k == 'annex']) == int(bool(supp))


def test_caption_before_previous_number():
    p = parts('第６条 本庁を設置する。\n\n（目的）\n第７条 市長が別に定める。\n\n'
              '      第３章 本庁\n（内部組織）\n第８条 市長が定める。', 'l:jp-example', 'ja')
    assert [t for k, t, _ in p if k == 'heading' and t.startswith('（')] == ['（目的）', '（内部組織）']
    assert [t for k, t, _ in p if k == 'division'] == ['第３章 本庁\n（内部組織）\n第８条 市長が定める。']
    assert not any('第３章' in t for k, t, _ in p if k == 'provision')


SEC = ('ENACTED by the Legislature.\n\nShort title\n\n## Section 1.\n\n'
       'This Ordinance may be cited as the Test Ordinance.\n\n'
       'Issue of funds\n\n## Section 2.\n\n')


def test_terminal_after_caption():
    p = parts(SEC + 'The issue is authorised.\n\n   SCHEDULE 1\n\nEXPENDITURE\nItem   Amount', 's:tc-example')
    assert [t for k, t, _ in p if k == 'annex'] == ['SCHEDULE 1\n\nEXPENDITURE\nItem   Amount']
    assert any(k == 'provision' and t.endswith('is authorised.') for k, t, _ in p)
    assert any(k == 'heading' and t == 'Issue of funds' for k, t, _ in p)


@pytest.mark.parametrize('words', ['', 'The amounts included in\n', '“The following terms apply.\n'])
def test_caption_not_evidence(words):
    p = parts(SEC + words + 'SCHEDULE 1\n\nEXPENDITURE\nItem   Amount', 's:tc-example')
    assert not any(k == 'annex' for k, *_ in p)


def test_terminal_before_subscription():
    p = parts('Art. 1º Esta lei aprova os cargos.\n\nArt. 2º Esta lei entra em vigor.\n\n'
              'Anexo\n\nCargos em comissão\n\n1 – Diretor\n\nRio de Janeiro, em 31 de julho de 1937.',
              '2:br-example')
    assert [t for k, t, _ in p if k == 'annex'] == ['Anexo\n\nCargos em comissão\n\n1 – Diretor']
    assert any(k == 'furniture' and t.startswith('Rio de Janeiro') for k, t, _ in p)
    assert any(k == 'provision' and t.endswith('entra em vigor.') for k, t, _ in p)


ACT = ('Short title\n\n## 1.\n  1. This Act may be cited as the Example Act.\n'
       'Forms\n\n## 2.\n  2. The forms in the Schedule may be used.\n\n')
FORMS_BLOCK = ('  SCHEDULE\n  (Section 2)\n\nFORM 1\n\nIN WITNESS WHEREOF I have signed.\n\n'
               'FORM 2\n\nApplication for review')
RULES = ('  FEES RULES – SECTION 2\n(S.R.O. 5/2020)\nCommencement\n[2 January 2021]\n'
         'Short title\n\n## 1.\n  1. These Rules may be cited as the Fees Rules.\n'
         'Amounts\n\n## 2.\n  2. The fee shall be computed as follows.')


def test_section_displays_and_distinct_rules():
    p = parts(ACT + FORMS_BLOCK + '\n\n' + RULES + '\n\nSCHEDULE\n\n## 1.\n  1. Amount...... $5', 's:ms-example')
    articles = [(t, parent) for k, t, parent in p if k == 'provision']
    assert len(articles) == 4
    assert [t.splitlines()[0] for t, _ in articles] == ['## 1.', '## 2.'] * 2
    assert articles[0][1] == articles[1][1] != articles[2][1] == articles[3][1]
    assert [t for k, t, _ in p if k == 'annex'] == [FORMS_BLOCK.strip(), 'SCHEDULE\n\n## 1.\n  1. Amount...... $5']
    assert [t for k, t, _ in p if k == 'heading' and t == 'Short title'] == ['Short title'] * 2
    assert not any(k == 'furniture' for k, *_ in p)


@pytest.mark.parametrize('act', [ACT.replace('2. The', '3. The'), ACT.replace('## 2.', '## 3.'),
                                 ACT.replace('This Act may', 'The terms may'), ACT.replace('This Act', '“This Act')])
def test_not_an_enacted_run(act):
    p = parts(act, 's:ms-example')
    assert sum(k == 'provision' for k, *_ in p) == 1


TBL1 = (' ' * 52 + 'SCHEDULE 1\n (Section 2)\nCONSOLIDATED FUND - EXPENDITURE\n'
        'HEAD          AMOUNT\n   TOTAL FUND     200,123,000.00\n')
TBL2 = (' ' * 50 + 'SCHEDULE 2\n (Section 3)\nDEVELOPMENT FUND - CAPITAL\n'
        'HEAD          AMOUNT\n   TOTAL FUND     100,040,000\n')


@pytest.mark.parametrize('second,pair', [(TBL2, True), (TBL2.replace('Section 3', 'Section 2'), False)])
def test_parallel_tables_after_caption(second, pair):
    p = parts(SEC + 'The issue is authorised.\n\n' + TBL1 + second, 's:tc-example')
    expected = [TBL1.strip(), second.strip()] if pair else [(TBL1 + second).strip()]
    assert [t for k, t, _ in p if k == 'annex'] == expected
    assert any(k == 'provision' and t.endswith('is authorised.') for k, t, _ in p)


DATES = ['부 칙 [1995-1-5]\n① (시행일) 이 조례는 공포한 날부터 시행한다.',
         '부 칙 [1999-6-23]\n이 조례는 공포한 날부터 시행한다.',
         '부 칙 [2013. 12. 20.]\n\n## 제1조(시행일)\n\n제1조(시행일) 이 조례는 공포한 날부터 시행한다.']


def test_dated_series_before_display():
    p = parts(BODY + '\n\n제2조 삭제 <2020.9.29.>\n  ' + '\n'.join(DATES), 'l:kr-example', 'ko')
    attached = [(t, owner) for k, t, owner in p if k == 'annex']
    assert [t for t, _ in attached] == DATES
    assert len({parent for _, parent in attached}) == 1
    assert not any('부 칙' in t for k, t, _ in p if k == 'provision')


def test_addendum_display_and_echo():
    tail = '## 부 칙\n\n부 칙\n이 조례는 공포한 날부터 시행한다.'
    p = parts(BODY + '\n\n' + tail, 'l:kr-example', 'ko')
    assert [t for k, t, _ in p if k == 'annex'] == [tail]


@pytest.mark.parametrize('tail', ['「다음과 같다.\n' + DATES[0] + '\n」',
                                  '다음과 같이 개정한다.\n' + DATES[0],
                                  '신구조문대비표\n현행 개정안\n제2조 삭제 <2020.9.29.>\n' + DATES[0]])
def test_dated_insertion(tail):
    p = parts(BODY + '\n\n' + tail, 'l:kr-example', 'ko')
    assert not any(k == 'annex' for k, *_ in p)
    if tail.startswith('신구조문대비표'):
        assert [t for k, t, _ in p if k == 'unparsed'] == [tail]
        assert [t for k, t, _ in p if k == 'provision'] == [BODY]
