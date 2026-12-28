# proof-id: pf-1e9093037a4c
"""New Mexico, Administrative Code, title 2, chapter 20 (disposal of public property), items B and C.
Text: "fair market value is under five thousand dollars ($5,000)" ... "fair market value is over five thousand dollars ($5,000)".
Encoded: the two rows as printed. Assumed: no other row of the provision takes in the value.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.gap(5000, 'dollars')
