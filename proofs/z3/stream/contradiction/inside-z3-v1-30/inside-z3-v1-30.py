# proof-id: pf-c7fd52d00471
"""United States, Public Law 115-132, findings.
Text: "landed on Iwo Jima on Friday, February 19, 1945".
Read again on 23 December 2026 on the official page (govinfo.gov, PLAW-115publ132): the words are there as quoted.
Encoded: the printed date in the Gregorian calendar, in force there since 1752. Assumed: nothing else.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.weekday_is_wrong(1945, 2, 19, 'Friday')
