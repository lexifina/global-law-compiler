# proof-id: pf-af6fa8c86673
"""California, constitution article XXI section 2(c)(5) and Government Code section 8252.5(b)(1): a redistricting commission with eight members left.
Text: "Nine members of the commission shall constitute a quorum. Nine or more affirmative votes shall be required for any official action"; a vacancy "shall be
filled by the commission within the 30 days".
That duty is for vacancies before 31 December of a year ending in two; later ones "may" be filled the same way (8252.5(b)(2), 2026). Without a commission that can act
the maps come from masters named by the Supreme Court (article XXI section 2(j)): what stops is the commission, not the map.
Encoded: members, those present and in favour, those hired by the commission, those appointed from outside, those who leave, in one step.
Assumed: filling a vacancy is an official action, and nobody else may fill it. Both are readings; routes.py shows what follows if one of them is given up.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

n, p, y, hired, left, after, outside = Ints('members present in_favour hired left after outside')
def step(quorum=9, votes=9):
    return [n >= 0, n <= 14, p >= 0, p <= n, y >= 0, y <= p, hired >= 0, outside >= 0, left >= 0, n + hired + outside <= 14, after == n + hired + outside - left, after >= 0,
            Implies(hired > 0, And(p >= quorum, y >= votes))]

ok = Exists([p, y], And(*step()))
always('the commission can hire somebody exactly when nine or more members are left', ok == And(n >= 9, n + hired <= 14), n >= 0, n <= 14, hired > 0, outside == 0, left == 0, after == n + hired)
always('eight or fewer stay eight or fewer, whatever they do; so also after any number of steps', after <= 8, step(), n <= 8, outside == 0)
check('the duty to fill the seat cannot be met with eight', 'unsat', step(), n == 8, hired >= 1)
q, v = Ints('quorum votes')
always('for any quorum q and any number v of votes: n members can hire exactly when n is at least both', Exists([p, y], And(p >= q, y >= v, 0 <= y, y <= p, p <= n)) == And(n >= q, n >= v), n >= 0, q >= 0, v >= 0)
control('dropping only the quorum does not help', 'unsat', step(quorum=0), n == 8, hired > 0)
control('dropping only the nine votes does not help', 'unsat', step(votes=0), n == 8, hired > 0)
control('dropping both does', 'sat', step(8, 8), n == 8, hired > 0)
control('one member from outside does', 'sat', step(), n == 8, outside == 1, left == 0, after == 9)
control('nine can fill all the rest', 'sat', step(), n == 9, hired == 5, left == 0, after == 14)
done()
