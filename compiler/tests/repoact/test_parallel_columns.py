"""Contents, bilingual enactments and damaged early ordinances."""
import pytest

from .test_shared_boundaries import _nodes


MB = '''Chapter 43          Chapitre 43
120
EXPLANATORY NOTE    NOTE EXPLICATIVE
Not part of this act.
121
CHAPTER 43          CHAPITRE 43
ACT                 LOI
The Legislative Assembly of Manitoba enacts as
follows:

C.C.S.M. c. A amended       Modification du c. A
1     This amends           1     La loi

2     Add this:             2     Ajouter :
Title                       Titre
24.1(1) The board           24.1(1) Conseil
122
Board Act, S.M. 2025, c. 43       Conseil
L.M. 2025, c. 43

Exception                  Exception
24.1(2) Except             24.1(2) Sauf

Coming into force          Entrée en vigueur
3     This Act              3     La loi
The King's Printer          L'Imprimeur du Roi
123
'''
GY = '''Section
Arrangem nt of sections
2.
Assent
PART II
3.
Effect
AN 0RDTNANC • to provide for elections
Enacted by the Legislature of British Guiana:
PART I
r.
This Ordinance may be cited as Election Ordinance.
2.
First line
.D. 1958.)
ELECTION
( To. 32
ELECTIONS).
Second line
PART II
Effect
3.
Appointment
PART III
Date
4.
It takes effect.
Passed by the Legislature.
Clerk\x03
'''


def test_manitoba_parallel_columns():
    rows, _ = _nodes(MB, 's:ca-mb', lang='en')
    pairs = [(n, t) for n, t in rows if n['kind'] == 'provision']
    assert [n.get('label_raw') for n, t in pairs] == ['1', '2', '3']
    assert 'Modification du' in pairs[0][1] and '1     La loi' in pairs[0][1]
    assert len(pairs[1][0]['segments']) == 2 and '122' not in pairs[1][1]
    assert pairs[-1][1].startswith('Coming') and 'Printer' not in pairs[-1][1]
    assert any(n['kind'] == 'note' and 'EXPLANATORY' in t for n, t in rows)
    assert sum(n['kind'] == 'furniture' for n, t in rows) == 5


def test_ordinance_ocr_composite():
    rows, _ = _nodes(GY, 'n:gy', lang='en')
    pairs = [n for n, t in rows if n['kind'] == 'provision']
    assert [n.get('label_raw') for n in pairs] == ['2.', '3.', '4.']
    assert len(pairs[0]['segments']) == 2
    assert any(n['kind'] == 'unparsed' and t.startswith('r.') for n, t in rows)
    assert sum(n['kind'] == 'heading' for n, t in rows if t.startswith('PART')) == 3
    assert rows[-1][0]['kind'] == 'furniture'


@pytest.mark.parametrize('unit,text', [
    ('s:ca-mb', MB.replace('3     La', '7     La')),
    ('n:gy', GY.replace('PART III', 'PART IV')),
    ('n:gy', GY.replace('Enacted by', 'Provided by')),
])
def test_require_complete_evidence(unit, text):
    rows, _ = _nodes(text, unit, lang='en')
    assert not any(n.get('label_raw') in ('2', '2.') for n, t in rows)


MB_TABLE = MB.replace('ACT                 LOI', '''TABLE OF CONTENTS          TABLE DES MATIÈRES
1 Definitions               1 Définitions
2 Amendments
2 Modifications
3 Coming into force         3 Entrée en vigueur
CHAPTER 43          CHAPITRE 43
ACT                 LOI''').replace('Coming into force          Entrée en vigueur\n3     This Act              3     La loi', '''FINAL                       DISPOSITIONS
PROVISIONS                  FINALES

Coming into force          Entrée en vigueur
3(1)     This Act           3(1)     La loi

3(2)     Except this        3(2)     Sauf''')


def test_two_chapters_are_contents_then_body():
    rows, _ = _nodes(MB_TABLE, 's:ca-mb', lang='en')
    assert any(n['kind'] == 'furniture' and 'TABLE OF CONTENTS' in t for n, t in rows)
    assert any(n['kind'] == 'heading' and 'FINAL' in t and 'PROVISIONS' in t for n, t in rows)
    pairs = [(n.get('label_raw'), t) for n, t in rows if n['kind'] == 'provision']
    assert [label for label, t in pairs] == ['1', '2', '3']
    assert pairs[2][1].startswith('Coming') and '3(2)' in pairs[2][1]


@pytest.mark.parametrize('a,b', [('3 Coming', '4 Coming'), ('3(2)     Sauf', '3(3)     Sauf'),
                                 ('3(2)', '3(4)'), ('TABLE OF CONTENTS', 'TABLE OF TERMS')])
def test_parallel_table_requires_agreement(a, b):
    rows, _ = _nodes(MB_TABLE.replace(a, b), 's:ca-mb', lang='en')
    assert not any(n.get('label_raw') == '3' for n, t in rows)


@pytest.mark.parametrize('first', [True, False])
def test_column_number_can_lag_one_line(first):
    right = ' ' * 61 + '3(1)     La loi'
    left = '3(1)     This Act'
    text = MB_TABLE.replace('3(1)     This Act           3(1)     La loi',
                            '\n'.join([right, left] if first else [left, right]))
    rows, _ = _nodes(text, 's:ca-mb', lang='en')
    pairs = [(n.get('label_raw'), t) for n, t in rows if n['kind'] == 'provision']
    assert [lab for lab, _ in pairs] == ['1', '2', '3']
    assert pairs[-1][1].startswith('Coming') and 'La loi' in pairs[-1][1]


@pytest.mark.parametrize('prefix', ['', '\n'])
def test_chapter_citation_overflows_before_first_section(prefix):
    running = 'Title in English,               Titre français' + prefix + ' S.M. 2025, c. 43\nsuite du titre, L.M. 2025, c. 43'
    text = MB_TABLE.replace('follows:', 'follows:\n122\n' + running).replace(
        '122\nBoard Act, S.M. 2025, c. 43       Conseil\nL.M. 2025, c. 43',
        '123\n' + running).replace('Roi\n123', 'Roi\n124')
    rows, _ = _nodes(text, 's:ca-mb', lang='en')
    assert [n.get('label_raw') for n, t in rows if n['kind'] == 'provision'] == ['1', '2', '3']
    assert sum('suite du titre' in t for n, t in rows if n['kind'] == 'furniture') == 2


GU = '''GUYANA.
STATE PENSIONS ACT 1971.
Arrangement of Sections
1.
Short title.
2.
Interpretation .
. 3.
Qualifying service.
THE LAWS OF GUY ANA
[A.O. 1971
AN ACT to provide for pensions.
Enacted by the Parliament of Guyana:-
Short title.
1.
This Act may be cited as the State Pensions Act 1971.
In this Act, unless the context otherwise requires -
"child" includes a minor.
3. ( 1) Whenever service
STATE RENSIONS
qualifies,
THE LAWS OF GUYANA
[AD. 1971
the applicant shall apply.
Passed by the National Assembly in December.
'''
BG = '''Arrangement of Sections.
Section
1.
Short title.
2.
Amendment of section 3.
An Ordinance to amend the law.
Enacted by the Legi lature of Briti h
uiana :-
1.
This Ordinance may be cited as the Order.
A.D. 1958.
Short title.
No. 35)
THE LAWS OF BRITISH GUIANA
[A.D. 1958
Amendment of
2. Notwithstanding that Act.
Passed by the Legislative Council.
Printed by the Government Printers.
'''


def test_arrangement_damaged_designation():
    rows, stats = _nodes(GU, 'n:gy', lang='en')
    assert stats['provisions'] == 2
    assert stats['count_exception']['toc'] == 3
    assert [n.get('label_raw') for n, _ in rows if n['kind'] == 'provision'] == ['1.', '3.']
    assert any(n['kind'] == 'unparsed' and t.startswith('In this Act') for n, t in rows)
    assert any(n['kind'] == 'provision' and len(n['segments']) == 3 for n, _ in rows)
    assert rows[-1][0]['kind'] == 'furniture'


def test_arrangement_ordinance():
    rows, stats = _nodes(BG, 'n:gy', lang='en')
    assert stats['provisions'] == 2
    assert 'count_exception' not in stats
    assert [n.get('label_raw') for n, _ in rows if n['kind'] == 'provision'] == ['1.', '2.']
    assert not any('Short title' in t or 'Passed by' in t for n, t in rows if n['kind'] == 'provision')
    assert any(n['kind'] == 'note' and 'Arrangement' in t for n, t in rows)
    assert rows[-1][0]['kind'] == 'furniture'


@pytest.mark.parametrize('text', [GU.replace('2.\nInterpretation', '4.\nInterpretation'),
                                  GU.replace('Interpretation', 'Application'),
                                  BG.replace('Passed by', 'Read by'), BG.replace('2. Not', '3. Not')])
def test_only_with_matching_short_title_series(text):
    rows, _ = _nodes(text, 'n:gy', lang='en')
    assert not any(n.get('label_raw') == '1.' for n, _ in rows)
