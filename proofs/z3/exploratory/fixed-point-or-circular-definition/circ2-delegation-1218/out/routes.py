# proof-id: pf-445d78cd2bcb
"""Taiwan, Constitutional Court Procedure Act article 30: can eight judges first remove the rule that asks for ten, and then decide?
Text: article 30 as in independent.py; articles 37 and 52: a judgment has effect, and a statute declared unconstitutional loses it, when the judgment takes effect;
article 43 interim orders need the count of article 30(1) (read here at its most generous, without the nine votes).
Encoded: a history of any length; step k has `floor(k)` = article 30(2) still applies. A step ends it only by a judgment or interim order made under the count
that applies at that step. Decided otherwise: judgment 114-Hsien-Pan-1 of 2025 set article 30(2) aside, on constitutional grounds outside this count (see independent.py).
Assumed: no new appointment and no other source of power; an outside source is the flag `outside`.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

S, R, E, P, Y = Ints('seated recused excluded taking_part in_favour'); N = S - R - E
counts = [S >= 0, S <= 15, R >= 0, E >= 0, N >= 0, P >= 0, P <= N, Y >= 0, Y <= P]
share = And(3 * P >= 2 * N, 2 * Y > N)                      # 30(1): two thirds take part, more than half agree
few = And(N >= 7, P == N, 4 * Y >= 3 * N)                   # 30(5), (6): more than seven recused, at least seven left, all take part, three quarters agree
strike = If(R > 7, few, And(share, P >= 10, Y >= 9))         # 30(2): ten take part, nine agree

floor = Function('floor_applies', IntSort(), BoolSort()); k, n = Ints('k n'); outside = Bool('outside_source'); eight = [S == 8, R == 0, E >= 0]
interim = And(share, P >= 10)
lifts = lambda applies: If(applies, Or(strike, interim), share)
always('with eight judges, a rule that applies at step k still applies at step k + 1', floor(k + 1), counts, eight, floor(k), Implies(Not(floor(k + 1)), lifts(floor(k))))
always('so it applies at every step, however long they go on', floor(n + 1), floor(0), n >= 0, ForAll([k], Implies(And(k >= 0, floor(k)), floor(k + 1))), floor(n))
control('an outside source ends it at once', 'sat', floor(0), Not(floor(1)), outside, Implies(Not(floor(1)), Or(outside, lifts(floor(0)))), counts, eight)
control('two more judges end it from inside', 'sat', counts, S == 10, R == 0, E == 0, strike)

order, vote, effect = Ints('order vote effect'); allowed = Bool('allowed')
check('the judgment cannot rest on its own effect: it is voted before it takes effect', 'unsat', vote < effect, allowed == (effect <= vote), allowed)
check('two petitions cannot lend each other that effect either', 'unsat', *[x for v, e, other in [(Int('v1'), Int('e1'), Int('e2')), (Int('v2'), Int('e2'), Int('e1'))] for x in (v < e, other <= v)])
v, e = Function('v', IntSort(), IntSort()), Function('e', IntSort(), IntSort())
always('nor can any chain of them: each judgment that leans on the one before takes effect later', e(k + 1) > e(k), v(k + 1) < e(k + 1), e(k) <= v(k + 1))
low = [S == 8, R == 0, P == 5, Y >= 3]
check('the court took two steps, both needed: article 30(2) aside', 'unsat', counts, low, E == 3, strike)
check('and the three who stayed away not counted', 'unsat', counts, low, E == 0, share)
control('with both, three of five are enough', 'sat', counts, low, E == 3, Y == 3, share)
control('two of five are not', 'unsat', counts, S == 8, R == 0, P == 5, E == 3, Y == 2, share)
done()
