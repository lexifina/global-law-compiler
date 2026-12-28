# proof-id: pf-385398c50617
"""United States, 42 U.S.C. section 402(h)(1)(D) and (2): a second parent whose own admission lowers the limit he had to meet.
Text: a parent is entitled if his old-age benefit is "less than 82 1/2 percent of the primary insurance amount ... if the amount of the parent's insurance
benefit for such month is determinable under paragraph (2)(A) (or 75 percent of such primary insurance amount in any other case)"; (2)(B) sets 75 percent for any
month "for which more than one parent is entitled".
Encoded: base P, old-age benefit R of parent B; parent A has none; a, b = entitled. Assumed: both claims filed in the same month (a parent who files later is paid under (2)(C), so his limit is
75 percent and the first keeps 82 1/2: one answer); the limit is read from the
actual number of entitled parents. The regulation (20 C.F.R. 404.370, 404.373) tests a claimant as if admitted: then there is one answer.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

P, R, R2, solo, joint = Reals('base old_age_B old_age_A solo joint'); a, b = Bools('a b'); facts = [P > 0, R >= 0]
limit = lambda both: If(both, joint * P, solo * P); rates = [solo == Q(33, 40), joint == Q(3, 4)]
actual = And(a, b == (R < limit(And(a, b))))
always('no answer fits exactly when B has from 75 to below 82.5 percent of the base', Not(Exists([a, b], actual)) == And(joint * P <= R, R < solo * P), facts, rates)
always('for any two rates, the second not above the first, the gap runs from one to the other', Not(Exists([a, b], actual)) == And(joint * P <= R, R < solo * P), facts, joint >= 0, joint <= solo)
always('below the gap both are entitled, above it only A', b == (R < joint * P), facts, rates, actual)
check('a base of $1,080 and an old-age benefit of $864: no answer', 'unsat', rates, P == 1080, R == 864, actual)
asif = And(a, b == (R < limit(BoolVal(True))))
control('tested as if admitted, B is out and A alone is entitled: one answer', 'unsat', rates, P == 1080, R == 864, asif, b)
always('that reading always gives an answer', Exists([a, b], asif), facts, rates)
control('a later claim, limit 75 percent whatever the other gets: B is out, one answer', 'unsat', rates, P == 1080, R == 864, a, b == (R < joint * P), b)
control('an old-age benefit of $809 is below both limits', 'unsat', rates, P == 1080, R == 809, actual, Not(b))
two = And(a == (R2 < limit(b)), b == (R < limit(a)))
always('two parents both in the gap, each tested against the other: either one, not both, not neither', two == (a != b), facts, rates, joint * P <= R, R < solo * P, joint * P <= R2, R2 < solo * P)
done()
