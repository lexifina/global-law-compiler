# proof-id: pf-b4d53f926f5d
"""Australia, Social Security Act 1991 sections 1064, 1070L and 1070W: rent help for two partners who both rent. Each gets the pension only if the other does not.
Text: the rent table halves the cap for a person whose partner is receiving a pension increased by rent assistance; a pension whose rate is nil is not payable
(section 44(1)); a person receives a payment from the day it is payable (section 23(2)).
Encoded: B base rate, F full rent addition, D the income reduction, each per partner; a, b = the partner receives a pension that rent help increased.
Assumed: equal partners, rent high enough for both caps, first claims of the same day, no assets reduction, no other payment.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
from z3 import *
from claim import always, check, control, done

B, F, D, h = Reals('B F D h'); a, b, a2, b2 = Bools('a b a2 b2'); base = [B > 0, F > 0, D >= 0]
def gets(other, part): return And(B + If(other, part * F, F) - D > 0, D < B + F)
def law(x, y, part=RealVal('1/2')): return And(x == And(gets(y, part), B + If(y, part * F, F) - D > If(B > D, B - D, 0)), y == And(gets(x, part), B + If(x, part * F, F) - D > If(B > D, B - D, 0)))
band = And(D >= B + F / 2, D < B + F)
always('two different answers fit exactly when the reduction lies from B + F/2 up to, not including, B + F', Exists([a, b, a2, b2], And(law(a, b), law(a2, b2), Or(a != a2, b != b2))) == band, base)
always('in that band one partner is paid and the other is not, either way round', law(a, b) == (a != b), base, band)
always('below it both are paid', law(a, b) == And(a, b), base, D < B + F / 2)
always('above it neither is', law(a, b) == And(Not(a), Not(b)), base, D >= B + F)
always('for a cap cut to any share h of the full one the band runs from B + hF to B + F', Exists([a, b, a2, b2], And(law(a, b, h), law(a2, b2, h), Or(a != a2, b != b2))) == And(D >= B + h * F, D < B + F), base, h > 0, h < 1)
rate = lambda o: If(B + If(o, F / 2, F) - D > 0, B + If(o, F / 2, F) - D, 0)
always('at a reduction of B + F/2 the one who is paid gets F/2 and the couple gets the same either way', And(rate(b) + rate(a) == F / 2, Or(rate(a) == 0, rate(b) == 0)), base, law(a, b), D == B + F / 2)
control('if the first decision is kept fixed when the second is made, the first claimant wins: one answer', 'unsat', base, band, a == gets(False, RealVal('1/2')), b == gets(a, RealVal('1/2')), Not(And(a, Not(b))))
control('if the cut did not depend on the partner, one answer', 'unsat', base, a == gets(True, RealVal('1/2')), b == gets(True, RealVal('1/2')), a2 == gets(True, RealVal('1/2')), b2 == gets(True, RealVal('1/2')), Or(a != a2, b != b2))
control('and a full cap for both leaves none unpaid in the band', 'unsat', base, band, Not(And(gets(True, RealVal(1)), gets(True, RealVal(1)))))
done()
