"""Lithuanian section lines inside a chapter of an approved document (FX1b, 18 Dec 2026; V11 class C): 'PIRMASIS
SKIRSNIS' / caption, 'Antrasis skirsnis', 'TREČIAS SKIRSNIS' open sections of the chapter instead of ending the point
before. Shortened from TAR 2024/05904 and l:lt-vilniaus-miesto 2022/e8e9e380."""
from .test_lt_approved_f14 import STAMP, build, decision, paths, text_of

DOC = '''
PATIKRINIMŲ ATLIKIMO TVARKOS APRAŠAS

I SKYRIUS
BENDROSIOS NUOSTATOS

1. Aprašas nustato patikrinimų tvarką.

2. Apraše vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos įstatyme.

II SKYRIUS
PATIKRINIMŲ ORGANIZAVIMAS

3. Patikrinimai organizuojami pagal metinį planą.

PIRMASIS SKIRSNIS
PAVEDIMAI ATLIKTI PATIKRINIMUS

4. Pavedimas pasirašomas.

5. Pavedimas registruojamas.

Antrasis skirsnis
PATIKRINIMŲ ATLIKIMAS

6. Patikrinimas atliekamas vietoje.

TREČIAS SKIRSNIS
PAŽEIDIMŲ ŠALINIMO KONTROLĖ

7. Pažeidimų šalinimas kontroliuojamas.

III SKYRIUS
BAIGIAMOSIOS NUOSTATOS

8. Aprašas keičiamas įsakymu.
'''


def test_section_lines_open_sections_of_the_chapter():
    text = decision('1-6', STAMP + DOC)
    rows, _ = build(text)
    provs = [n for n in rows if n['kind'] == 'provision']
    assert not [n['ext']['path'] for n in provs if 'skirsnis' in text_of(rows, text, n).lower()]
    assert paths(rows)[2:] == [['ann:1', 'pt:%d' % n] for n in range(1, 9)]
    par = {n['node_key']: n['parent_key'] for n in rows}
    heads = {text_of(rows, text, n).strip().split('\n')[0]: n for n in rows if n['kind'] == 'division'}
    chap2 = heads['II SKYRIUS']['node_key']
    for h in ('PIRMASIS SKIRSNIS', 'Antrasis skirsnis', 'TREČIAS SKIRSNIS'):
        assert par[heads[h]['node_key']] == chap2


def test_section_line_not_holding_the_next_point_stays_text():
    doc = DOC.replace('PIRMASIS SKIRSNIS\nPAVEDIMAI ATLIKTI PATIKRINIMUS\n\n4.', 'PIRMASIS SKIRSNIS\nPAVEDIMAI\n\n9.')
    text = decision('1-6', STAMP + doc)
    rows, _ = build(text)
    assert not any(text_of(rows, text, n).strip().startswith('PIRMASIS') for n in rows if n['kind'] == 'division')
