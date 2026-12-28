# proof-id: pf-4a1949c915bc
"""Delaware, Administrative Code, title 24, chapter 1700, rule 12.2 (first renewal of a medical registration).
Text: "for more than 1 year" ... "for less than 1 year" (time licensed in Delaware).
Encoded: the two rows as printed. Assumed: no other row of the provision takes in the value.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.gap(1, 'year')
