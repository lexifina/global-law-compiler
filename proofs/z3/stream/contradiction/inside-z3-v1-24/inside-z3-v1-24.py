# proof-id: pf-901098f46d86
"""Isle of Man, TT Motorcycle Show Order 2007 (SD 426/07), article 1.
Text: "means Monday 7 June 2007".
Encoded: the printed date in the Gregorian calendar, in force there since 1752. Assumed: nothing else.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.weekday_is_wrong(2007, 6, 7, 'Monday')
