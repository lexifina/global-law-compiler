# proof-id: pf-93074f47a8a1
"""Kenya, Mining Act 2016, section 30(5): three grounds of exclusion joined by "and". Narrower form of the third part of rdz3a-1.
Text: "shall not be qualified for appointment ... if that person— (a) is an undischarged bankrupt; (b) suffers from physical or mental infirmity ...; and
(c) has been convicted of an offence whose term of imprisonment exceeds six months."
Encoded: the exclusion test of section 30(5) alone, with "and" as printed and with "or".
Assumed: nothing about section 30(4) or other laws, which may exclude the same people.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'lib'))
from z3 import *
from claim import always, check, control, done
from lists import joined

bankrupt, infirm, convicted = Bools('bankrupt infirm convicted'); months = Real('months')
G = dict(a=bankrupt, b=infirm, c=And(convicted, months > 6)); D = [months >= 0, Implies(Not(convicted), months == 0)]
both, either = joined(G, D)
grounds = Sum([If(g, 1, 0) for g in G.values()])
always('the two readings part exactly for people with one or two of the three grounds', (both != either) == And(grounds >= 1, grounds <= 2), D)
always('as printed, all three are needed', both == (grounds == 3), D)
control('six months exactly is no ground', 'unsat', D, months == 6, G['c'])
done()
