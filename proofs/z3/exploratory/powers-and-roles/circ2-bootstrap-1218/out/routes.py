# proof-id: pf-dcf38e2890cc
"""California, constitution article XXI section 2(c)(5) and Government Code section 8252.5(b)(1): a redistricting commission with eight members left.
Text: "Nine members of the commission shall constitute a quorum. Nine or more affirmative votes shall be required for any official action"; a vacancy "shall be
filled by the commission within the 30 days".
Also: Government Code section 1772 and constitution article V section 5 (the Governor appoints where "no mode is provided by law").
Encoded: who can make one valid appointment in a commission of eight: the commission, the Governor, or an earlier decision.
Assumed: the constitution's words as given; each reading that would open a way is one flag, all false on the ordinary reading.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

unusable, necessity, not_official, founders, earlier = Bools('unusable_mode_is_no_mode necessity_exception hiring_is_not_official_action rule_of_first_eight_extended approved_earlier')
n, y = Ints('members votes'); commission, governor, filled = Bools('commission governor filled')
rules = [n >= 0, n <= 14, y >= 0, y <= n, Implies(commission, Or(y >= 9, And(Or(necessity, not_official, founders), y >= 8))), Implies(governor, And(unusable, n < 9)), filled == Or(commission, governor, earlier)]
ways = Or(unusable, necessity, not_official, founders, earlier)
always('with eight members the seat can be filled exactly if one of five readings or facts is accepted', Exists([y, commission, governor, filled], And(*rules, filled)) == ways, n == 8)
check('on the ordinary reading it cannot', 'unsat', rules, n == 8, Not(ways), filled)
for name, flag in [('the Governor may appoint where the mode cannot be used', unusable), ('necessity lets eight act', necessity), ('hiring is no official action', not_official), ('the rule for the first eight is extended', founders), ('approved before the resignations', earlier)]:
    control(f'accepting one is enough: {name}', 'sat', rules, n == 8, flag, *[Not(f) for f in (unusable, necessity, not_official, founders, earlier) if f is not flag], filled)
always('with nine or more members none is needed', Exists([y, commission, governor, filled], And(*rules, filled)), n >= 9, n <= 14)
done()
