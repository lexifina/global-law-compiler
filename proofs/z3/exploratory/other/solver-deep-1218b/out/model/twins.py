# proof-id: pf-f0e22922162a
"""Germany, works council elected by lists: with a later name on the list the replacement works, whatever the numbers.
Text: Works Constitution Act 15(2) and Election Regulation 5: seats reserved for the sex in the minority; 15(1)-(5): lists share the seats by votes / 1, 2, 3 ...; if the
reserved seats are missing, the last winner gives way to the next person of that sex on the same list; 17(2): who declines is followed by the person named
"in der Reihenfolge nach ihr", of the same sex if the reserved seat would otherwise be lost, with 15(5) nos. 2 to 5 applied correspondingly.
Assumed: "nach ihr" means further down the list only. This is not certain: 15(4) and 15(5) no. 5 may send the seat back to the first name passed over.
Section 20: with one list only the vote is on persons, so a second valid list took part and won no seat.
Encoded: one list that has won all of any number of seats s and has n names; its s-th winner gave way to the only person of the minority, at position p,
s < p < n, who then declines; the next name down the list follows. The counterpart to the case p = n in sensitivity.py.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
from z3 import *
from claim import always, check, control, done

s, n, p, x = Ints('seats names promoted person'); base = [s >= 1, p > s, p < n]; before = lambda x: Or(And(x >= 1, x < s), x == p); after_ = lambda x: Or(And(x >= 1, x < s), x == p + 1)
check('seven seats, 14 names, B8 promoted', 'sat', base, s == 7, n == 14, p == 8)
always('the follower is on the list and was not elected', And(p + 1 <= n, Not(before(p + 1))), base)
always('everyone else keeps the seat, and only one person changes', And(Implies(And(before(x), x != p), after_(x)), Implies(And(after_(x), Not(before(x))), x == p + 1)), base)
control('names higher up are passed over even here: the person who gave way', 'sat', base, x == s, Not(after_(x)), x < p)
control('planted fault: were the follower dropped, only s - 1 people would be left', 'unsat', base, after_(p))
done()
