"""Printed designations belong to their leaf; position is not a designation."""
import pytest
from compiler.tests.courts2.test_courts2 import BR, HR, TR, build, rec, run_all, failed


def check(court, text, expected, types=None):
    b, _ = build(court, [rec(court, court + '-numbering', text)])
    results, _ = run_all(b)
    assert not failed(results)
    data = text.encode()
    got = {}
    for n in b.rows('node'):
        _, a, z, _ = n['segments'][0]
        if n.get('label_raw'):
            assert n['label_source'] == 'text'
            assert data[a:z].startswith(n['label_raw'].encode())
            got[a] = n['label_raw']
        elif n['kind'] == 'paragraph':
            assert n.get('label_source') == 'counted'
        if types and n['kind'] in {'paragraph', 'heading'}:
            for prefix, kind in types.items():
                if data[a:z].startswith(prefix.encode()):
                    assert n['kind'] == kind, prefix
    assert got == {data.index(s.encode()): raw for s, raw in expected.items()}


def test_hr_reasoning_noncontiguous():
    text = HR.replace('Prvostupanjskom', '''1. Prvo pitanje.

Navodi glase: „Izreka.

2. Drugo pitanje.“

2. Sljedeće pitanje.

2.1. Prigovor se odbija.

3. Prvostupanjskom''')
    check('hr-vsrh', text, {'1. Prvo ': '1.', '2. Sljedeće': '2.', '2.1. Prigovor': '2.1.',
                            '3. Prvostupanjskom': '3.'})


@pytest.mark.parametrize('a,b,c', [('1)', '2)', '3)'), ('I.', 'II.', 'III.')])
def test_hr_operative(a, b, c):
    text = HR.replace('Revizija tužitelja', f'''{a} Odbija se žalba.

{b} Ukida se presuda.

„Odbija se tužbeni zahtjev.“

{c} Revizija tužitelja''')
    check('hr-vsrh', text, {a+' Odbija': a, b+' Ukida': b, c+' Revizija': c})


def test_hr_date_docket_and_citation_continuations():
    text = HR.replace('Prvostupanjskom', '''U smislu čl. 15. st.

1. t. 3. zakona.

2. siječnja 2016.

3. 4. 2022.

I. Kž-47/2010.

II. Kž-48/2010.

Prvostupanjskom''')
    check('hr-vsrh', text, {})


def test_tr_numbered_order_and_party_list():
    text = TR.replace('KARŞI TARAF', '1- ...\n2- ...\nKARŞI TARAF') + '''KARAR SONUCU:
Açıklanan nedenlerle;
1.2577 sayılı Kanun uyarınca istemin reddine,
2.Davanın reddine,
3. Dosyanın gönderilmesine,
4. 20/04/2016 tarihinde oybirliğiyle karar verildi.
'''
    check('tr-danistay', text, {'1.2577': '1.', '2.Dava': '2.', '3. Dosyanın': '3.', '4. 20/': '4.'})


def test_tr_disposition_not_heading_and_actual_subheading():
    text = TR + '''1- Birinci istem yönünden:
Dava konusu işlem incelendi.
2- İkinci istem yönünden:
KARAR SONUCU:
1- TEMYİZ İSTEMİNİN REDDİNE,
2- Dosyanın gönderilmesine,
3- 20/04/2016 tarihinde oybirliğiyle karar verildi.
'''
    check('tr-danistay', text, {'1- Birinci': '1-', '2- İkinci': '2-', '1- TEMYİZ': '1-',
                                '2- Dosyanın': '2-', '3- 20/': '3-'},
          {'1- TEMYİZ': 'paragraph', '1- Birinci': 'heading'})


def test_tr_no_date_statute_or_amount():
    text = TR + '''KARAR SONUCU:
1.01.2017 tarihinde
2.02.2017 tarihinde
1.200,00 TL ve
2.500,00 TL
2577 sayılı Kanun.
'''
    check('tr-danistay', text, {})


def test_br_hierarchy_and_typography():
    text = BR.replace('1 - CONHECIMENTO.', '''I – AGRAVO

1. CONHECIMENTO

2. MÉRITO

2.1. RECURSO DE REVISTA

II – RECURSO DE REVISTA

1 - CONHECIMENTO

2 - MÉRITO

O caso foi analisado.''')
    check('br-tst', text, {'I – AGRAVO': 'I –', '1. CONHECIMENTO': '1.', '2. MÉRITO': '2.',
                           '2.1. RECURSO': '2.1.', 'II – RECURSO': 'II –',
                           '1 - CONHECIMENTO': '1 -', '2 - MÉRITO': '2 -'})


def test_br_amounts_chamber_and_statute_numbers():
    text = BR.replace('1 - CONHECIMENTO.', '''1.000,00 reais.

2.000,00 reais.

1ª Turma e

2ª Turma.

Lei nº

1.234/90.

2.345/90.''')
    check('br-tst', text, {})


def test_hr_hierarchical_witnesses():
    text = HR.replace('Prvostupanjskom', '''1. Odluka je donesena.

2. 1. Žalba je podnesena.

2. 2. U žalbi je navedeno.

3. Na prijedlog je odgovoreno.

4.1 Prvi prigovor.

4.2 Drugi prigovor.

5. Prvostupanjskom''')
    check('hr-vsrh', text, {'1. Odluka': '1.', '2. 1. Žalba': '2. 1.', '2. 2. U': '2. 2.',
                            '3. Na': '3.', '4.1 Prvi': '4.1', '4.2 Drugi': '4.2',
                            '5. Prvostupanjskom': '5.'})


@pytest.mark.parametrize('left,right', [('„', '“'), ('', '')])
def test_hr_nested_questions(left, right):
    text = HR.replace('Prvostupanjskom', f'''1. Podnesena je žalba.

1.1. Pitanja glase:

1. {left}Je li dopušteno?{right}

2. {left}Je li točno{right}?

2. Žalba se odbija.

3. Prvostupanjskom''')
    check('hr-vsrh', text, {'1. Podnesena': '1.', '1.1. Pitanja': '1.1.',
                            '2. Žalba': '2.', '3. Prvostupanjskom': '3.'})


def test_hr_adjacent_blocks_with_internal_pairs():
    text = HR.replace('Prvostupanjskom', '''1. Izreka glasi:

"I. Nalaže se «isplata».

II. Odbija se zahtjev."

2. Ponovno je odlučeno:

"I. Žalba se odbija.

II. Žalba se prihvaća."

3. Prvostupanjskom''')
    check('hr-vsrh', text, {'1. Izreka': '1.', '2. Ponovno': '2.', '3. Prvostupanjskom': '3.'})


def test_hr_bare_roman_operative():
    text = HR.replace('Revizija tužitelja', '''I Odbija se žalba.

II Ukida se presuda.

III. Revizija tužitelja''')
    check('hr-vsrh', text, {'I Odbija': 'I', 'II Ukida': 'II', 'III. Revizija': 'III.'})


def test_br_label_spaces_and_docket():
    text = BR.replace('1 - CONHECIMENTO.', '''1 . 1 . CONHECIMENTO

2 . 1 . MÉRITO

902-85.2011.5.04.0662 RECURSO DE REVISTA

E-AGRAVO DE INSTRUMENTO''')
    check('br-tst', text, {'1 . 1 . CONHECIMENTO': '1 . 1 .', '2 . 1 . MÉRITO': '2 . 1 .'})


def test_tr_adjacent_odd_openings_are_not_a_quotation():
    text = TR + '''1) İnceleme yönünden:
"Dava konusu işlem incelendi.
2) Sonuç yönünden:
"Dava reddedildi.
3) Temyiz yönünden:
'''
    check('tr-danistay', text, {'1) İnceleme': '1)', '2) Sonuç': '2)', '3) Temyiz': '3)'})


@pytest.mark.parametrize('court,outer', [('br-tst', '“”'), ('hr-vsrh', '„“'), ('tr-danistay', '“”')])
@pytest.mark.parametrize('inside', ['«abc»', '"abc"', '„abc“'])
def test_inside_quote_pairs(court, outer, inside):
    from compiler.frontends.courts2.printed import printed
    lines = [f'Text: {outer[0]}Text {inside}.', '1. Text.', '2. Text.'+outer[1], '1. Text.', '2. Text.']
    us = [(0, 0, t) for t in lines]
    labels = [('reasoning', 'paragraph')] * len(us)
    assert printed(us, labels, list(range(len(us))), court, 'reasoning') == {3: '1.', 4: '2.'}


def test_hr_header_docket_between_reasoning_fragments():
    text = HR.replace('Prvostupanjskom', '''Tužitelj navodi da

Rev 1/2020-2

je protivna strana odgovorila.

Rev 2/2020-2

Prvostupanjskom''')
    b, _ = build('hr-vsrh', [rec('hr-vsrh', 'hr-reference', text)])
    at = text.encode().index(b'navodi da')
    got = {text.encode()[a:z]: n['kind'] for n in b.rows('node') for _, a, z, _ in n['segments']
           if a > at and text.encode()[a:z].startswith(b'Rev ')}
    # FX10c: a running case number between two complete paragraphs is page furniture too (R-HR triage 591bf18a
    # draw 2, class hr-hr-short-form-running-case: typed paragraph it was counted as body text)
    assert got == {b'Rev 1/2020-2': 'note', b'Rev 2/2020-2': 'note'}


def test_tr_claims_after_header():
    text = TR.replace('İstemin Özeti', '''DAVANIN KONUSU :
1. 12/10/2021 tarihli işlemin
1.1. 1. maddesinin,
1.2. 4. maddesinin,
2. 12/10/2021 tarihli işlemin iptali istenilmektedir.
İstemin Özeti''')
    check('tr-danistay', text, {'1. 12/': '1.', '1.1. 1.': '1.1.', '1.2. 4.': '1.2.', '2. 12/': '2.'},
          {'1. 12/': 'paragraph', '1.1. 1.': 'paragraph'})
