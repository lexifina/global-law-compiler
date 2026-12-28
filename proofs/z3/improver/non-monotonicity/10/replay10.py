# proof-id: pf-6376a46a280c
"""Comoros, electoral code (law 22-017/AU), article 209: overspending of 10 to 11% has no fine, and a small overspend can cost more than a larger one.
Text: a fine of ten times the excess "si le dépassement est inférieur à 10% du plafond"; twenty times "si le dépassement se situe entre 11 et 50 % du plafond";
"Si le dépassement est supérieur à 50% du plafond" the file goes to the constitutional electoral chamber.
Encoded: x is the excess in per cent of the ceiling, any real number above zero; "entre" with or without its ends; also whole per cents and whole francs.
Assumed: "l'une des sanctions suivantes" gives one sanction per excess.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done

x, k, P, D = Reals('x k P D'); m = Int('m')
def covered(x, k=11, ends=True): return Or(x < 10, And(x >= k, x <= 50) if ends else And(x > k, x < 50), x > 50)
always('with the ends counted, no sanction exactly from 10% up to but not including 11%', Not(covered(x)) == And(x >= 10, x < 11), x > 0)
always('without the ends, none from 10 to 11% and at 50%', Not(covered(x, ends=False)) == Or(And(x >= 10, x <= 11), x == 50), x > 0)
always('in whole per cents, 10% is without sanction', Not(covered(ToReal(m))) == (m == 10), m > 0)
always('no excess has two sanctions', Not(Or(And(x < 10, x >= 11), And(x <= 50, x > 50))))
always('for every lower figure k, "entre k et 50" leaves no gap and no overlap exactly when k = 10', And(ForAll([x], Implies(x > 0, covered(x, k))), ForAll([x], Not(And(x < 10, x >= k)))) == (k == 10), k > 0, k <= 50)
def fine(x, k=11): return If(x < 10, 10 * x, If(And(x >= k, x <= 50), 20 * x, 0))       # in per cent of the ceiling
y = Real('y')
always('up to 50%, a larger excess costs less exactly when it lies in the gap and the smaller one below it', (fine(x) > fine(y)) == And(x < 10, y >= 10, y < 11), 0 < x, x < y, y <= 50)
always('for every ceiling P above zero some spending D falls in the gap', Exists([D], And(10 * P <= 100 * (D - P), 100 * (D - P) < 11 * P)), P > 0)
f, p = Ints('francs_over ceiling'); hit = And(10 * p <= 100 * f, 100 * f < 11 * p)
always('in whole francs, for every ceiling of 91 francs or more', Exists([f], hit), p >= 91)
check('and never below 10 francs', 'unsat', p > 0, p < 10, hit)
control('"entre 10 et 50 %": no gap', 'unsat', x > 0, Not(covered(x, 10)))
control('"entre 10 et 50 %": a larger excess never costs less up to 50%', 'unsat', 0 < x, x < y, y <= 50, fine(x, 10) > fine(y, 10))
control('"entre 9 et 50 %": 9.5% would have two sanctions', 'sat', x == Q(19, 2), x < 10, x >= 9)
done()
