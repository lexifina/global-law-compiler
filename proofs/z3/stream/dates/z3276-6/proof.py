# proof-id: pf-f3e68bf57f93
"""Sweden, social insurance code (2010:110), chapter 12, sections 12, 15 a and 41 e: rounding makes 97 days out of 96.
Text: 12 "under högst 96 dagar sammanlagt för föräldrarna"; 15 a each parent gets the share of those days that matches the parent's share of the
days left; "avrundas till närmaste hel dag, varvid halv dag avrundas uppåt" (to the nearest day, half a day up).
Encoded: x and y days left to the two parents, x + y > 96; share a = 96x/(x+y) rounded, b likewise. Each parent starts with 240 days (480 / 2).
Section 15 b divides the days by halves, not by shares, where a parent becomes entitled only after the fourth year; that case is left out.
Assumed: joint custody and one child, both parents insured from the birth.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done, equal

p, q, T = Real('p'), Real('q'), Int('T'); near = lambda v: ToInt(v + Q(1, 2)); half = lambda v: ToReal(ToInt(v + Q(1, 2))) == v + Q(1, 2)
always('for every number of days T and every split, two rounded shares make T, or T + 1 exactly when both shares end in a half',
       near(p) + near(q) == If(half(p), T + 1, T), p + q == ToReal(T))
x, y, a, b = Ints('x y a b')
def rounds(d): return [And(2 * d * a - d <= 192 * x, 192 * x < 2 * d * a + d), And(2 * d * b - d <= 192 * y, 192 * y < 2 * d * b + d)]
left = [x == 240 - 166, y == 240 - 186]                      # one parent has used 166 days, the other 186
check('74 and 54 days left: 56 and 41 days, 97 in all', 'sat', left, rounds(128), a == 56, b == 41)
check('nothing else follows from the rounding rule', 'unsat', left, rounds(128), a + b != 97)
check('so section 12 and section 15 a cannot both be kept', 'unsat', left, rounds(128), a + b <= 96)
cases = [(u, v) for u in range(241) for v in range(241) if u + v > 96 and (192 * u) % (u + v) == 0 and (192 * u // (u + v)) % 2]
equal('splits with this result, of all splits of what is left of 240 days each', len(cases), 198)
sums = {(192 * u + u + v) // (2 * (u + v)) + (192 * v + u + v) // (2 * (u + v)) for u in range(241) for v in range(241) if u + v > 96}
equal('the total is never anything but 96 or 97', sorted(sums), [96, 97])
control('one day less used: 96', 'unsat', x == 240 - 165, y == 54, rounds(129), a + b != 96)
control('half a day rounded down for one parent: 96', 'sat', left, 2 * 128 * a + 128 == 192 * x, rounds(128)[1], a + b == 96)
done()
