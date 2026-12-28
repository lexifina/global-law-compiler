# proof-id: pf-55a6617a6143
"""Isle of Man, Temporary Suspension of Parking Places Order 2005 (SD 43/05), article 3.
Text: "until 6.00 p.m. on Friday 7th February 2005".
Encoded: the printed date in the Gregorian calendar, in force there since 1752. Assumed: nothing else.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.weekday_is_wrong(2005, 2, 7, 'Friday')
