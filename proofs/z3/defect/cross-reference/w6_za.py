# proof-id: pf-9abbdfecc3b8
"""South Africa, electoral act schedule 1A (as replaced by act 1 of 2023), items 5 and 6: a party can have more regional seats than its whole share.
Text: 5(a), (b) regional quota = votes / (seats + 1), one added, "disregarding fractions"; (d) the rest "in sequence of the highest surplus"; 6(a) to (c) the same
over both ballots and 400 seats; 6(d) the compensatory seats are that result less the party's regional seats.
Encoded: whole votes; region A with 20 seats, where party P stands, and the rest of the country; 400 seats, no independent candidate, no ties.
Assumed: the held text says nothing on a negative number in 6(d). The three cases are examples, not forecasts.
Correction: an earlier version said that P cannot fall below zero if its voters vote alike on both ballots and turnout is even. That was an effect of
three lists and 10 to 20 million votes: with four lists it can.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from z3 import *
from claim import always, check, control, done, equal, number
from seats import largest_surplus, surplus_count

def country(lists, *more, seats=20, size=(10_000_000, 20_000_000)):
    here, rest, second, regional, share = (IntVector(n, lists) for n in ('here', 'rest', 'second', 'regional', 'share')); V = Sum(here) + Sum(rest)
    both = [a + b + c for a, b, c in zip(here, rest, second)]
    facts = [x >= 0 for x in here + rest + second] + [rest[0] == 0, Sum(second) == V, V >= size[0], V <= size[1]]
    facts += largest_surplus(here, seats, regional, Int('quota_here'), 'a') + largest_surplus(both, 400, share, Int('quota_all'), 'b')
    return facts + [f(here, second, V) for f in more] + [share[0] < regional[0]], (here, both, regional, share)
even = lambda h, s, V: 200 * Sum(h) == 20 * V; alike = lambda h, s, V: s[0] == h[0]
def shown(name, lists, *more):
    facts, (here, both, regional, share) = country(lists, *more); m = check(name, 'sat', facts)
    value = lambda xs: [number(m, x) for x in xs]
    equal('  the count by plain arithmetic is the same', (surplus_count(value(here), 20), surplus_count(value(both), 400)), (value(regional), value(share)))
shown('P stands on the regional ballot only, turnout even: a negative number', 3, even, lambda h, s, V: s[0] == 0)
shown('half of the voters of P also vote for it nationally, turnout in A low: a negative number', 3, lambda h, s, V: 2 * s[0] >= h[0], lambda h, s, V: And(200 * Sum(h) <= 20 * V, 400 * Sum(h) >= 20 * V))
shown('all voters of P vote alike, turnout even, four lists: a negative number', 4, even, alike)
control('the same with three lists: never', 'unsat', country(3, even, alike)[0])
v, s, q = Ints('v s q')
control('if every party had only its whole quotas and the national quota were no larger, nothing could be negative', 'unsat', v >= 0, q >= 1, s >= q, v / q < v / s)
done()
