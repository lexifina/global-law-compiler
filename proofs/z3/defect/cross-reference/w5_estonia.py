# proof-id: pf-3502ab7d2fe4
"""Estonia, Riigikogu election act, section 62: the districts can give out more seats than they have, and more than 101 in all.
Text: (1) quota = valid votes of the district / its seats; (3) a party gets as many seats as its votes exceed the quota, one more "kui häälte jääk moodustab
vähemalt 75 protsenti lihtkvoodist", and one if its votes are at least 75% of the quota; (4) the seats not given in the districts are compensation seats.
Encoded: q = a party's votes in quotas, a real number, so the q of a district add up to its m seats; seats = whole part of q, one more from 3/4 on.
Any number of districts, seats and parties. The example has the same five lists in twelve districts of 5 to 15 seats.
Assumed: no single candidate reaches the quota outside these lists; exact whole numbers of quotas are avoided in the example. The held text does not
say what happens when (4) leaves a negative number.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from z3 import *
from claim import always, check, control, done, equal

q, fracs = Reals('q fracs'); whole, bonus = ToInt(q), If(q - ToReal(ToInt(q)) >= Q(3, 4), 1, 0); seats = whole + bonus
lists, over = Ints('lists_with_a_bonus over')
always('every party: a bonus seat gives at most a quarter of a quota too much, and no bonus nothing', 4 * (ToReal(seats) - q) <= ToReal(bonus), q >= 0)
always('every party: nobody loses three quarters of a quota or more', ToReal(seats) > q - Q(3, 4), q >= 0)
S, B, P = Ints('seats_so_far bonuses_so_far m0'); W = Real('quotas_so_far')
always('any number of parties: added up, the seats too many stay within a quarter of the bonuses (next party)', 4 * (ToReal(S + seats) - W - q) <= ToReal(B + bonus), 4 * (ToReal(S) - W) <= ToReal(B), q >= 0, W >= 0)
always('so k seats too many in a district need at least 4 k parties with a bonus', lists >= 4 * over, 4 * (ToReal(S) - W) <= ToReal(lists), W == ToReal(P), over == S - P)
m = Int('m'); a, b = Reals('a b')
def gives(*qs): return Sum([ToInt(x) + If(x - ToReal(ToInt(x)) >= Q(3, 4), 1, 0) for x in qs])
four = [m >= 3, a == ToReal(m) - Q(9, 4), b == Q(3, 4)]
always('every district of three seats or more: three parties at 3/4 and one at m - 9/4 give one seat too many', And(gives(a, b, b, b) == m + 1, a + 3 * b == ToReal(m)), four)
always('and up to 15 seats each of them has 5% of the district', And(20 * b >= ToReal(m), 20 * a >= ToReal(m)), four, m <= 15)
check('three parties can never do it', 'unsat', [x >= 0 for x in Reals('x y z')], Sum(Reals('x y z')) == ToReal(m), m >= 1, gives(*Reals('x y z')) > m)
SIZES = [10, 13, 15, 7, 5, 6, 8, 7, 8, 8, 8, 6]; equal('twelve districts', (sum(SIZES), len(SIZES)), (101, 12))
def count(votes, m):
    V = sum(votes); return sum(v * m // V + (4 * (v * m % V) >= 3 * V) for v in votes)
tables = [[1000 * m - 3040, 760, 760, 760, 760] for m in SIZES]            # votes; 1,000 to a seat
equal('seats given in the districts of the example, compensation seats left', (sum(map(count, tables, SIZES)), 101 - sum(map(count, tables, SIZES))), (113, -12))
equal('every list has at least 5% in every district', all(20 * v >= sum(t) for t in tables for v in t), True)
always('no list of the example is at an edge: 76% of a quota and 96% above whole quotas', And(Q(76, 100) > Q(3, 4), Q(96, 100) > Q(3, 4), Q(96, 100) < 1))
control('without the 75% sentences a party never gets more than its quotas, so a district never gives too many', 'unsat', q >= 0, ToReal(whole) > q)
control('with a full quota needed for the bonus there is none', 'unsat', q >= 0, q - ToReal(whole) >= 1)
control('three parties at 74% and one at m - 2.22: no seat too many', 'unsat', m >= 3, gives(ToReal(m) - Q(222, 100), Q(74, 100), Q(74, 100), Q(74, 100)) > m)
done()
