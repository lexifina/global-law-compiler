# proof-id: pf-57d36d3912f9
"""Croatia, European Parliament elections (law 92/2010 as amended by 23/2013, decision 32/2024): no list may reach the 5% needed for a seat.
Text: seats go to lists "ako ... dobiju najmanje 5% danih glasova birača"; "bira se 12 članova iz Republike Hrvatske"; seats go to the largest quotients
of the votes by 1 to the number of members.
Encoded: k lists and their shares of the votes as real numbers. Example: the 25 lists of 2024 with an invented result of 750,000 votes.
Assumed: every ballot is valid for one list; no rule lowers the 5% or repeats the vote, and none was found in the held law.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done, equal
from seats import dhondt

k, j = Ints('k j'); share, total = Reals('share total'); gate = Q(5, 100)
always('any number of lists: if j lists are all under 5% they have under j times 5% (first step)', total + share < 1 * gate, j == 0, total == 0, share < gate, share >= 0)
always('any number of lists: and one more adds under 5% (next step)', total + share < (j + 1) * gate, j >= 1, total < j * gate, share < gate, share >= 0)
always('so all lists can miss the 5% only if there are 21 or more', k >= 21, total == 1, total < k * gate)
always('and with 21 or more an even result does it', And(share < gate, k * share == 1), k >= 21, share == 1 / ToReal(k))
votes = [30012 - i for i in range(25)]; T = 750000
equal('the example: 25 lists, all different, every vote used, best list', (sum(votes), len(set(votes)), max(votes) * 100 < 5 * T), (T, 25, True))
seats = IntVector('seats', 25); allowed = [Implies(s > 0, 100 * v >= 5 * T) for s, v in zip(seats, votes)]
check('no seat can be given, let alone twelve', 'unsat', [s >= 0 for s in seats], Sum(seats) > 0, allowed)
result = [1] * 12 + [0] * 13
control('without the 5%: the twelve best lists get one seat each', 'sat', dhondt(votes, seats, 12), [a == b for a, b in zip(seats, result)])
control('and nothing else', 'unsat', dhondt(votes, seats, 12), Or(*[a != b for a, b in zip(seats, result)]))
control('with 20 lists at least one reaches the 5%', 'unsat', k == 20, total == 1, total < k * gate)
done()
