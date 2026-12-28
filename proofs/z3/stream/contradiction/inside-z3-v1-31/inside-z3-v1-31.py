# proof-id: pf-a5d6b8f799e3
"""Isle of Man, Temporary Footway Closure Order 2006 (SD 178/06), article 3.
Text: "from 6.00am on Sunday 1 April 2006 until 6.00pm on Sunday 1 October 2006".
Encoded: the printed date in the Gregorian calendar, in force there since 1752. Assumed: nothing else.
The second date is a Sunday, so only the first is wrong.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.equal('1 October 2006', Q.NAMES[Q.z3.simplify(Q.weekday(*map(Q.z3.IntVal, (2006, 10, 1)))).as_long()], 'Sunday')
Q.weekday_is_wrong(2006, 4, 1, 'Sunday')
