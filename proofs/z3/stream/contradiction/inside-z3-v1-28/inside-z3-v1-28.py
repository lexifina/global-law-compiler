# proof-id: pf-a0d8fe2607be
"""Isle of Man, Borough of Douglas right turn order 2007 (SD 323/07), article 3.
Text: "from 6.45pm on Thursday 19 April 2007 until 11,30pm on Thursday 29 April 2007".
Encoded: the printed date in the Gregorian calendar, in force there since 1752. Assumed: nothing else.
The first date is a Thursday, so the two dates, ten days apart, cannot share a weekday.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

y = Q.z3.Ints('a b')
Q.check('two days ten apart fall on one weekday', 'unsat', (y[0] + 6) % 7 == (y[1] + 6) % 7, y[1] == y[0] + 10)
Q.weekday_is_wrong(2007, 4, 29, 'Thursday')
