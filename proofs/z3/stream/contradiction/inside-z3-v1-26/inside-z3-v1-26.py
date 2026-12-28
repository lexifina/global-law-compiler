# proof-id: pf-496f2dbf5b3f
"""Isle of Man, B22 West Baldwin Road speed limit order 2008 (SD 294/08), article 1.
Text: "at 6.00am on Tuesday 28 April 2008".
Encoded: the printed date in the Gregorian calendar, in force there since 1752. Assumed: nothing else.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.weekday_is_wrong(2008, 4, 28, 'Tuesday')
