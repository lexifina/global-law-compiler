# proof-id: pf-dd84bb5d1730
"""Germany, works council elected by lists: which reading of Election Regulation 17(2) fills the seat when the promoted last name declines?
Text: Works Constitution Act 15(2) and Election Regulation 5: seats reserved for the sex in the minority; 15(1)-(5): lists share the seats by votes / 1, 2, 3 ...; if the
reserved seats are missing, the last winner gives way to the next person of that sex on the same list; 17(2): who declines is followed by the person named
"in der Reihenfolge nach ihr", of the same sex if the reserved seat would otherwise be lost, with 15(5) nos. 2 to 5 applied correspondingly.
Section 20: with one list only the vote is on persons, so a second valid list took part and won no seat.
Encoded: one list that has won all of any number of seats s, with any number n of names, n > s. Its s-th winner gave way to the only person of the minority, at any
position p > s, who then declines. free(x): x is on the list, not elected, not p. No limits on s and n.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
from z3 import *
from claim import always, check, control, done

s, n, p, x, y = Ints('seats names promoted next other'); base = [s >= 1, p > s, p <= n]; free = lambda x: And(x >= s, x <= n, x != p)
check('list B of the first case: seven seats, 14 names, B14', 'sat', base, s == 7, n == 14, p == 14)
always('only later names count: nobody is free exactly when the promoted person stood last', And(p + 1 <= n, free(p + 1)) == (p < n), base)
check('... no later name at all when p is last', 'unsat', base, p == n, free(x), x > p)
always('n - s free names are passed over then', And(free(s), free(n - 1), Not(free(n))), base, p == n)
check('the seat stays with the list, nothing more: two people fit', 'sat', base, p == n, free(x), free(y), x != y)
always('first free name in the order of the list: the one who had given way, in every case', x == s, base, free(x), ForAll([y], Implies(free(y), x <= y)))
control('starting again at the top always finds somebody', 'unsat', base, Not(free(s)))
control('with a later name on the list the narrow reading works too', 'sat', base, p < n, free(x), x > p)
done()
