# proof-id: pf-850cde1b34a5
"""California, constitution article XXI section 2(c)(5) and Government Code section 8252.5(b)(1): a redistricting commission with eight members left.
Text: "Nine members of the commission shall constitute a quorum. Nine or more affirmative votes shall be required for any official action"; a vacancy "shall be
filled by the commission within the 30 days".
Also: Government Code section 1360 (oath "before any officer enters on the duties") and section 1780 (special districts: another body restores the quorum).
Encoded: the order of decision, appointment, oath and first vote of a new member; yes votes of the eight, of new members and of members from outside.
Assumed: as in proof.py; a member votes only after his appointment.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

decision, appointed, oath, votes_from = Ints('decision appointed oath votes_from'); old, new, outside = Ints('old new outside')
base = [old >= 0, old <= 8, new >= 0, outside >= 0, old + new + outside >= 9, decision <= appointed, Implies(new > 0, votes_from <= decision)]
check('a new member cannot give the vote that appoints him', 'unsat', base, appointed < oath, oath < votes_from, outside == 0)
check('nor without the oath', 'unsat', base, appointed < votes_from, outside == 0)
always('so the first valid decision needs a member from outside', outside >= 1, base, appointed < votes_from)
control('one such member is enough', 'sat', base, appointed < oath, oath < votes_from, outside == 1, new == 0)
control('if appointment and vote could be one moment, it would work', 'sat', base, appointed == votes_from, outside == 0)
done()
