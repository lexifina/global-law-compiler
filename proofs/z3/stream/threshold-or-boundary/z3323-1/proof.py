# proof-id: pf-6bc0ca9e5736
"""Türkiye, regulation 18830 (Plato vocational school), article 24: the row "85-80 | BA | 3,5" holds no mark or doubles another.
Text: the table gives 90-100 AA 4, 85-80 BA 3,5, 80-84 BB 3, 70-79 CB 2,5, 60-69 CC 2, 55-59 DC 1,5, 50-54 DD 1, 35-49 FD 0,5, 0-34 FF 0.
Encoded: the mark as a real number from 0 to 100; a mark in a row has that row's grade and one coefficient. Two readings of "85-80": as printed
(85 up to 80), and from 80 to 85.
Assumed: the held text is the version of February 2016; a later table may differ.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

x, c = Reals('mark coefficient'); domain = [x >= 0, x <= 100]
rows = dict(AA=(90, 100, 4), BA=(85, 80, 3.5), BB=(80, 84, 3), CB=(70, 79, 2.5), CC=(60, 69, 2), DC=(55, 59, 1.5), DD=(50, 54, 1), FD=(35, 49, .5), FF=(0, 34, 0))
def inside(r): return And(x >= r[0], x <= r[1])
def two(rows): return Or(*[And(inside(a), inside(b)) for i, a in enumerate(rows.values()) for b in list(rows.values())[:i] if a[2] != b[2]])
turned = {**rows, 'BA': (80, 85, 3.5)}; mended = {**rows, 'BA': (85, 89, 3.5)}
check('as printed: no mark gives BA', 'unsat', domain, inside(rows['BA']))
for g, r in rows.items():
    if g != 'BA': check(f'as printed: some mark gives {g}', 'sat', domain, inside(r))
always('as printed: the whole marks without a grade are 85 to 89', Not(Or(*[inside(r) for r in rows.values()])) == And(x >= 85, x <= 89), domain, IsInt(x))
always('turned round: a mark has two coefficients exactly from 80 to 84', two(turned) == And(x >= 80, x <= 84), domain)
check('turned round: no single coefficient at 82', 'unsat', domain, x == 82, [Implies(inside(r), c == r[2]) for r in turned.values()])
always('turned round: the whole marks without a grade are 86 to 89', Not(Or(*[inside(r) for r in turned.values()])) == And(x >= 86, x <= 89), domain, IsInt(x))
control('with 85-89 for BA, no mark has two coefficients', 'unsat', domain, two(mended))
control('with 85-89 for BA, every whole mark has a grade', 'unsat', domain, IsInt(x), Not(Or(*[inside(r) for r in mended.values()])))
control('with 85-89 for BA, some mark gives BA', 'sat', domain, inside(mended['BA']))
done()
