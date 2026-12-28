# proof-id: pf-33e76a079f7f
"""Romania, order 3325/2008, annex 1 (places at state universities, 57 rows): the total row and row 30 do not add up, and one correction cannot repair them.
Text: row 30: 37, 247, 84 and 92 places, total "462" (they make 460), of these "2" for Roma; the same row on sheet 30 of annex 5; TOTAL GENERAL "62000", its fields
make 61,998; article 3 "493" for Roma. All other rows and all columns add up.
Encoded: every printed figure may be right or wrong; a figure not marked wrong keeps its value. table.json holds the 57 rows (16 fields, total, Roma).
Assumed: totals are sums of their fields, columns of their rows; annex 5 repeats row 30.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import json
from z3 import *
from claim import always, check, control, done, equal

ROWS = json.loads((Path(__file__).parent / 'table.json').read_text())
NAT = [3632, 2594, 4445, 1349, 1861, 6193, 6933, 1665, 483, 1003, 1970, 24802, 546, 497, 3713, 312, 62000, 493]; F = range(16)
equal('rows whose fields do not make their total', [i + 1 for i, r in enumerate(ROWS) if sum(r[:16]) != r[16]], [30])
equal('row 30 and the national fields', (sum(ROWS[29][:16]), ROWS[29][16], sum(NAT[:16]), NAT[16]), (460, 462, 61998, 62000))
equal('columns that do not make the national row', [k for k in range(18) if sum(r[k] for r in ROWS) != NAT[k]], [])
def table(fixed):
    """The three places that fail (row 30, the national row, the sheet) as figures that may be wrong; the other rows keep their values unless fixed is False,
    when what they add to a column is free."""
    figures, laws = {}, []
    def cells(name, values): x = IntVector(name, 18); figures.update({f'{name}_{k}': (x[k], v) for k, v in enumerate(values)}); laws.extend([v >= 0 for v in x] + [Sum(x[:16]) == x[16]]); return x
    row, nat, sheet = cells('row30', ROWS[29]), cells('national', NAT), cells('sheet', ROWS[29])
    rest = [IntVal(sum(r[k] for r in ROWS) - ROWS[29][k]) if fixed else Int(f'rest_{k}') for k in range(18)]
    laws += [nat[k] == rest[k] + row[k] for k in range(18)] + [sheet[k] == row[k] for k in range(18)] + [nat[17] == 493]
    wrong = {n: Bool('wrong_' + n) for n in figures}
    return laws + [Implies(Not(wrong[n]), x == v) for n, (x, v) in figures.items()], wrong
# Row 30, the national row and the sheet share no figure and each fails by itself, whatever the other rows say: so three wrong figures at least,
# and with three every other row is right.
laws, wrong = table(False)
for place in ('row30', 'national', 'sheet'): check(f'{place}: at least one of its figures is wrong', 'unsat', laws, [Not(b) for n, b in wrong.items() if n.startswith(place)])
laws, wrong = table(True)
ways = [{f'{p}_{k}' for p in ('row30', 'national', 'sheet')} for k in range(17)]
for k, w in enumerate(ways): check(f'one field in all three places repairs it: no. {k + 1}', 'sat', laws, [Not(b) for n, b in wrong.items() if n not in w])
check('while the other rows stand, every repair, however many figures it changes, contains one of these 17', 'unsat', laws, [Or(*[Not(wrong[n]) for n in w]) for w in ways])
control('if the sheet were left out, two places would do', 'sat', [f for f in laws if 'sheet' not in str(f)], Sum([If(b, 1, 0) for b in wrong.values()]) <= 2)
ROWS[29][10] += 2; NAT[10] += 2; laws, wrong = table(True)
control('with 249 for 247 in all three places nothing is wrong', 'sat', laws, *[Not(b) for b in wrong.values()])
done()
