# proof-id: pf-9fe0b3c1044d
"""Indonesia, Jakarta, governor's regulation 2 of 2014, articles 14(2) and 15: which single figure would have to change (extends fo0530z13-DKI-2014-2).
Text: "seluruhnya berjumlah 28" and groups of 7, 4, 4, 3, 2, 2, 2 and 3 members, which add up to 27. Article 18(2)(e) makes the secretary a member; article
20(3) lists the secretary apart.
Encoded: any number of people; either nobody represents two groups, or people may represent several.
Assumed: articles 15(a) to (h) are the complete list of groups.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from boards import always, check, control, done, sizes

Q = [7, 4, 4, 3, 2, 2, 2, 3]; T, v = Ints('T v')
low, high = sizes(Q); check('groups give 7 to 27 members, never 28', 'unsat', T >= low, T <= high, T == 28)
apart, shared = T == Sum(Q), And(T >= low, T <= high)
always('nobody in two groups: 27 is the only total that fits', apart == (T == 27))
for g, q in zip('abcdefgh', Q):
    rest = [x for h, x in zip('abcdefgh', Q) if h != g]
    always(f'group {g}: with nobody in two groups only {q + 1} repairs it', (28 == sum(rest) + v) == (v == q + 1), v >= 0)
    always(f'group {g}: with people in several groups exactly {q + 1} to 28 repair it', And(28 >= max(rest), 28 >= v, 28 <= sum(rest) + v) == And(v >= q + 1, v <= 28), v >= 0)
x = Int('secretary_outside_the_groups')
always('one seat outside the groups repairs it, with nobody in two groups, and no other number does', (sum(Q) + x == 28) == (x == 1), x >= 0)
always('if the secretary sits in one of the groups the total stays below 28', T < 28, shared)
control('the total 27 fits', 'sat', shared, T == 27)
control('the total 6 is too small for group a alone', 'unsat', shared, T == 6)
done()
