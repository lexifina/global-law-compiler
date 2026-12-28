# proof-id: pf-ed60fda37751
"""Mexico, Torreón (Coahuila), police career service rules (gazette 104 of 28 December 2012), article 116: one score, two grades.
Text: "Al resultado le corresponderá una apreciación cualitativa, según el rango de calificación siguiente": Extraordinaria 100 a 96, Excelente 95 a 91,
Notable 90 a 86, Muy Buena 85 a 89, Buena 76 a 80, Regular 75 a 70, Insuficiente 69 o menos.
Encoded: the points as a real number from 0 to 100 and one grade per result; "a" joins the two ends in either order, both included.
Assumed: the columns of the printed table are aligned as listed; no rule says which row comes first.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

x, g = Real('points'), Int('grade'); domain = [x >= 0, x <= 100, g >= 0, g < 7]
rows = [('Extraordinaria', 96, 100), ('Excelente', 91, 95), ('Notable', 86, 90), ('Muy Buena', 85, 89), ('Buena', 76, 80), ('Regular', 70, 75), ('Insuficiente', 0, 69)]
def rules(rows): return [Implies(And(x >= a, x <= b), g == i) for i, (_, a, b) in enumerate(rows)]
always('a score has no possible grade exactly from 86 to 89', Not(Or(*[And(*[substitute(r, (g, IntVal(k))) for r in rules(rows)]) for k in range(7)])) == And(x >= 86, x <= 89), x >= 0, x <= 100)
check('87.5 points: no grade', 'unsat', domain, rules(rows), x == Q(175, 2))
check('88 points can be scored: five parts of 20', 'sat', domain, x == 88, *(lambda p: [Sum(p) == x] + [And(v >= 0, v <= 20) for v in p])(RealVector('part', 5)))
for name, other in (('Notable', 'Muy Buena'), ('Muy Buena', 'Notable')):
    left = [(n, a, b) if n != name else (n, 101, 101) for n, a, b in rows]; i = [n for n, _, _ in rows].index(other)
    control(f'without the row {name}, 88 points give {other} and nothing else', 'unsat', domain, rules(left), x == 88, g != i)
    control(f'without the row {name}, every score has a grade', 'unsat', x >= 0, x <= 100, *[Not(And(*[substitute(r, (g, IntVal(k))) for r in rules(left)])) for k in range(7)])
mended = [r if r[0] != 'Muy Buena' else ('Muy Buena', 81, 85) for r in rows]
control('with "85 a 81" for Muy Buena, every score has a grade', 'unsat', x >= 0, x <= 100, *[Not(And(*[substitute(r, (g, IntVal(k))) for r in rules(mended)])) for k in range(7)])
done()
