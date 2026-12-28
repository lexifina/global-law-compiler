# proof-id: pf-62c07b296c27
"""California, constitution article XXI section 2(c)(5) and Government Code section 8252.5(b)(1): a redistricting commission with eight members left.
Text: "Nine members of the commission shall constitute a quorum. Nine or more affirmative votes shall be required for any official action"; a vacancy "shall be
filled by the commission within the 30 days".
Encoded: 14 named seats in three groups (5, 5 and 4), a set of members, a set of votes; the same count as proof.py on named people.
Assumed: as in proof.py. The final maps also need three votes from each group.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

seat = [Bool(f'seat{i}') for i in range(14)]; vote = [Bool(f'vote{i}') for i in range(14)]; given = [Implies(v, s) for v, s in zip(vote, seat)]
count = lambda xs: Sum([If(x, 1, 0) for x in xs]); groups = [range(0, 5), range(5, 10), range(10, 14)]
acts = And(count(seat) >= 9, count(vote) >= 9); maps = And(acts, *[count([vote[i] for i in g]) >= 3 for g in groups])
check('no vote of eight or fewer members is an official action', 'unsat', given, count(seat) <= 8, acts)
check('nine members act only if all of them agree', 'unsat', given, count(seat) == 9, acts, Or(*[And(s, Not(v)) for s, v in zip(seat, vote)]))
check('members left in the numbers 3, 3 and 2 cannot approve maps', 'unsat', given, [count([seat[i] for i in g]) == k for g, k in zip(groups, (3, 3, 2))], maps)
control('3, 3 and 3 can', 'sat', given, [count([seat[i] for i in g]) == 3 for g in groups], maps)
control('nine members in the numbers 4, 3 and 2 can act but not approve maps', 'unsat', given, [count([seat[i] for i in g]) == k for g, k in zip(groups, (4, 3, 2))], maps)
control('they can act', 'sat', given, [count([seat[i] for i in g]) == k for g, k in zip(groups, (4, 3, 2))], acts)
done()
