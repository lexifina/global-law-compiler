# proof-id: pf-e4ebcecf1b6f
"""Canada, Not-for-profit Corporations Act sections 132, 154 and 168: no director and no voting member left, only members without a vote.
Text: 132(2) with no directors "the meeting may be called by any member"; 132(3) "If a corporation has neither directors nor members, the court may ...
make an order appointing the required number ... of directors"; articles that let only the directors accept voting members.
168(1) lets the court call a meeting, also at the request of the Director; such a meeting still has nobody who can vote.
Encoded: a moment for each event, each with its grounds at an earlier moment; b members without a vote. Assumed: these articles, no other court remedy
(sections 224 and 253 could give one), no agreement of members, no resignation of all.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[6] / 'lib'))
from z3 import *
from claim import always, check, control, done

directors, voter, order, start, b = Ints('directors voter order start members_without_vote'); NEVER = -1; happens = lambda x: x != NEVER
def ground(event, *grounds): return Implies(happens(event), Or(*[And(happens(g), g < event) for g in grounds]))
def rules(elect=(), enrol=(), narrow=False):
    return [start == 0, b >= 0] + [Or(x == NEVER, x > 0) for x in (directors, voter, order)] + [ground(directors, voter, order, *elect), ground(voter, directors, *enrol), Implies(happens(order), Or(b == 0, narrow))]
always('directors can come back exactly when no member at all is left', Exists([directors, voter, order], And(*rules()[1:], happens(directors))) == (b == 0), start == 0, b >= 0)
check('with twenty members without a vote they cannot, however the steps are ordered', 'unsat', rules(), b == 20, Or(happens(directors), happens(voter)))
control('if "members" in 132(3) means members who can vote, the court can act', 'sat', rules(narrow=True), b == 20, happens(directors))
control('if the members without a vote may elect, it works', 'sat', rules(elect=(start,)), b == 20, happens(directors))
control('if somebody else may accept a voting member, it works', 'sat', rules(enrol=(start,)), b == 20, happens(directors))
done()
