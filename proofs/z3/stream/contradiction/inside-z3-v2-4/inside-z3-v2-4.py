# proof-id: pf-038aee467396
"""WITHDRAWN. District of Columbia, Municipal Regulations, title 12, section 3202.11.2.3 (porches).
Text: "1. ... 60 feet to 70 feet wide. 2. ... more than 70 feet wide."
Reason: the first row runs to 70 feet and takes it in. The row "less than 70 feet" belongs to another section (3202.10.2.2), whose next row starts at
"70 feet or more". Read section by section, no width is missed. The checks below prove that, against the earlier claim.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

x = Q.z3.Real('x')
Q.always('porches: every width from 60 feet is in one of the two rows', Q.z3.Or(Q.z3.And(x >= 60, x <= 70), x > 70), x >= 60)
Q.always('balconies: every width over 60 feet is in one of the two rows', Q.z3.Or(Q.z3.And(x > 60, x < 70), x >= 70), x > 60)
Q.check('no width is in both rows of one section', 'unsat', Q.z3.Or(Q.z3.And(x <= 70, x > 70), Q.z3.And(x < 70, x >= 70)))
Q.control('the first row of one section with the second row of the other misses 70 feet', 'sat', x == 70, Q.z3.Not(x < 70), Q.z3.Not(x > 70))
Q.done()
