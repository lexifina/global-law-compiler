# proof-id: pf-ccf5303af26d
"""United Kingdom, Companies Act 2006 section 1159(1)(a) and Schedule 6: exactly when does the smallest cross-holding leave two readings?
Text, encoding and assumptions: see uk_subsidiary_fixpoints.py.
Encoded: A holds the share a of the votes in B and in C; B and C hold the share c of each other; all other votes are with outsiders; a and c any real numbers.
Found: two proper readings exactly when a <= 1/2 < a + c and c <= 1/2: under one A controls nobody, under the other both. Two copies side by side have four.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fractions import Fraction as Fr
from z3 import *
from claim import always, check, control, done, equal
from uk_subsidiary_fixpoints import build, differ, proper, reading, readings, rel

a, c = Reals('a c'); O = RealVal(0); h = [[O, a, a], [O, O, c], [O, c, O]]; dom = [a >= 0, c >= 0, a + c <= 1]; P, Q = rel(3, 'a'), rel(3, 'b'); two = [reading(3, h, P), reading(3, h, Q), proper(3, P), proper(3, Q), differ(3, P, Q)]
exact = And(2 * a <= 1, 2 * (a + c) > 1, 2 * c <= 1); F_ = BoolVal(False); T = BoolVal(True)
always('two proper readings only then', exact, dom, two)
none = [[F_] * 3] * 3; both = [[F_, T, T], [F_] * 3, [F_] * 3]
always('and always then: "nobody" and "B and C"', And(reading(3, h, none), reading(3, h, both)), dom, exact)
always('and no third one', Or(Not(differ(3, P, none)), Not(differ(3, P, both))), dom, exact, reading(3, h, P), proper(3, P))
control('at c = 1/5, a = 3/10 the second reading is gone', 'unsat', dom, two, a == Fr(3, 10), c == Fr(1, 5))
E = lambda x: [[0, Fr(3, 10), Fr(3, 10)], [0, 0, x], [0, x, 0]]
equal('least cross-holding on a grid of 1/100 at a = 30/100', min(i for i in range(0, 71) if len(readings(E(Fr(i, 100)))) == 2), 21)
n = 6; g, cons = build(n, True, 'p'); R = rel(n, 'p')
check('six companies in a line of holdings: a proper reading in which the first controls the last', 'sat', cons, reading(n, g, R), proper(n, R), R[0][5])
done()
