# proof-id: pf-7f2cb6f3611b
"""WITHDRAWN. Luxembourg, circular of 28 February 1903, article 12 of the annexed treaty.
Text: "sollen am 1. Februar" / "228" / "ministère des affaires étrangères, le 1er février 1903".
Reason: 228 is the page number of the gazette, which stands between the German and the French column in the held text. The date in the law is
1 February 1903. The claim that the law prints the year 228 is wrong; the arithmetic below is all that remains, and it says nothing about the law.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.not_a_year('228')
Q.control('the year the treaty states', 'sat', Q.z3.Int('y') == 1903, Q.z3.Int('y') >= 1000, Q.z3.Int('y') <= 9999)
Q.done()
