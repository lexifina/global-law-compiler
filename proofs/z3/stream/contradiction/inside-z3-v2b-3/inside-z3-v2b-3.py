# proof-id: pf-cf4f70ec2040
"""Andorra, decree of 26 October 2005 on housing aid, article 16, paragraph 2.
Text: "una durada superior a 24 setmanes" ... "el període de baixa és inferior a 24 setmanes".
Encoded: the two rows as printed. Assumed: no other row of the provision takes in the value.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
import inside_z3 as Q

Q.gap(24, 'weeks')
