# proof-id: pf-59942107bd34
"""Austria, ORF act section 20(1) no. 1: six council seats, one at least for each party in the main committee of the National Council.
Text: "Sechs Mitglieder werden von der Bundesregierung ... bestellt, wobei jede im Hauptausschuss des Nationalrates vertretene Partei" is to be represented by
at least one of them; "unter Berücksichtigung des Stärkeverhältnisses" gives no further seat.
Rules of procedure section 30: the National Council fixes the size of that committee and fills it by the d'Hondt method; 183 deputies.
Encoded: k parties in the committee, any k; s seats of the committee, 1 to 183; ties in the d'Hondt count may go either way.
Assumed: the two compositions below are examples of a possible National Council, not forecasts; six parties is the most there has been.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done, equal, number
from seats import dhondt, minimum_for_all

minimum_for_all(6)                                           # impossible exactly when more than six parties sit in the committee
s, h = Int('committee'), IntVector('h', 7); size = [s >= 1, s <= 183]
EQUAL, BAND = [27] + [26] * 6, [52, 45, 30, 17, 14, 13, 12]     # seven parties; BAND: each has 12 of 183 seats or more
equal('deputies', (sum(EQUAL), sum(BAND)), (183, 183))
check('seven almost equal parties: all seven sit in every committee of seven or more', 'unsat', size, s >= 7, dhondt(EQUAL, h, s), Or(*[x == 0 for x in h]))
check('seven parties of 52 to 12 deputies: all seven can sit in a committee of 13', 'sat', size, s == 13, dhondt(BAND, h, s), *[x >= 1 for x in h])
check('and must, in every committee of 13 or more', 'unsat', size, s >= 13, dhondt(BAND, h, s), Or(*[x == 0 for x in h]))
check('and cannot, in a smaller one', 'unsat', size, s < 13, dhondt(BAND, h, s), *[x >= 1 for x in h])
control('in a committee of six at least one of the seven is missing', 'unsat', size, s == 6, dhondt(EQUAL, h, s), *[x >= 1 for x in h])
done()
