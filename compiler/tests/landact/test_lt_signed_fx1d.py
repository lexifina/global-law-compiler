"""Lithuanian documents printed after the act's signer block (FX1d, 18 Dec 2026; V11 classes A and B): an approved
document under a stamp in mixed case whose act stands on the next lines ('Patvirtinta  Lietuvos Respublikos
Vyriausybės' / '2002 m. ... nutarimu Nr. 1890', TAR 2020/06766) opens an annex instead of staying in the act's
provision; the appendices of an appendix read in chapters and points (a model contract's '1 priedas', TAR 2020/19208) open
inside it instead of staying in its last point."""
from .test_lt_approved_f14 import DOC, STAMP, build, decision, paths, text_of

MIXED = ('Patvirtinta  Birštono savivaldybės tarybos\n2020 m. kovo 25 d. sprendimu Nr. 1-1\n'
         '(2024 m. liepos 11 d. sprendimo Nr. 1-6 redakcija)\n')

CONTRACT = '''
Birštono savivaldybės asmens su negalia gerovės tarybos nuostatų
1 priedas

PAVYZDINĖ SUTARTIS

I SKYRIUS
SUTARTIES DALYKAS

1. Šalys susitaria dėl paslaugų teikimo.

II SKYRIUS
BAIGIAMOSIOS NUOSTATOS

2. Sutartis įsigalioja ją pasirašius.

Sutarties
1 priedas

PASLAUGŲ SĄRAŠAS
Paslaugos pavadinimas
Paslaugos kaina
'''


def test_mixed_case_stamp_after_signer_opens_the_approved_document():
    text = decision('1-6', MIXED + DOC)
    rows, _ = build(text)
    provs = [n for n in rows if n['kind'] == 'provision']
    assert [p for p in paths(rows) if p[0] != 'ann:1'] == [['pt:1'], ['pt:2']]
    assert any(p[0] == 'ann:1' and p[-1] == 'pt:1' for p in paths(rows))
    assert not [n for n in provs if 'SKYRIUS' in text_of(rows, text, n) and n['ext']['path'][0] != 'ann:1']


def test_appendix_of_an_appendix_opens_inside_it():
    text = decision('1-6', STAMP + DOC + CONTRACT)
    rows, _ = build(text)
    ann = [n['ext']['path'] for n in rows if n['kind'] == 'annex']
    assert ['ann:1', 'ann:p1', 'ann:p1'] in ann
    last = [n for n in rows if n['kind'] == 'provision' and n['ext']['path'][-1] == 'pt:2'
            and 'ann:p1' in n['ext']['path']]
    assert last and 'PASLAUGŲ SĄRAŠAS' not in text_of(rows, text, last[0])
