# proof-id: pf-990fef4e0cc9
"""Australia, Social Security Act 1991 sections 23(2), 44(1), 1064, 1070L, 1070W and Administration Act 1999 section 98: the first day of two rent-paying partners.
Text: the rows of section 1070L (full cap where the partner is not receiving an increased pension, half where he is), 1070W (when a pension is "increased").
Encoded: rent R, threshold T, whether the couple's rent is halved, base B, cap F, income Y at the figure H + 2B + F; 1070W is used in one direction only.
Assumed: first claims of one day, no earlier payment, notice, veteran or work case. The same two answers as in proof.py follow from the raw rent figures.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
import re
import z3 as z
from z3 import *
import claim
from claim import always, control, done, equal

CONTROL = re.compile(r'''uncovered row''')
def ask(label, want, *facts): return claim.check(label, str(want), *facts, control=bool(CONTROL.search(label)))
F,B,H,T,R,Y=Reals('F B H threshold household income')
share=Bool('halve_expense')
facts=[F>0,B>0,H>=0,T>=0,R/2>=T+2*F/26,Y==H+2*B+F]
def pair(n): return Bools(n+'A '+n+'B')
rec,raised,due,card,prior,work=map(pair,['receipt','raised','due','card','prior','work'])
notice,bank,veteran,cash=map(pair,['notice','credit_loss','veteran','already_paid'])
rows=[]; rules=[]; triggers=[]; totals=[]
for i in range(2):
    j=1-i
    facts.extend(Not(x[i]) for x in (prior,work,notice,bank,veteran,cash))
    # SSA 1070W: encode sufficiency only; require a table row (1070L).
    other=raised[j]
    full,half=Not(other),And(other,rec[j])
    rows.append(Or(full,half))
    rent=If(share,R/2,R)
    source=(rent-T)*3/If(full,4,8)
    cap=If(full,F/26,F/52)
    addition=26*If(source<cap,source,cap)
    reduction=((Y+Y)/2-H)/2
    raw=B+addition-reduction
    totals.append(raw)
    # At this witness no negative or zero-clamping convention needed.
    rules += [due[i]==(raw!=0),Implies(due[i],rec[i]),
              Implies(rec[i],Or(due[i],And(prior[i],work[i]),cash[i])),
              Implies(And(rec[i],raw>0,B<=reduction),raised[i]),
              Implies(due[i],card[i]),
              Implies(card[i],Or(due[i],And(prior[i],Or(work[i],work[j]))))]
    # Necessary conditions only. If impossible, additional guards cannot help.
    starts=And(rec[j],Not(prior[j]))
    triggers += [And(rec[i],starts), # Admin 98(1)(a,b), same-day receipt
                 And(prior[i],starts), # alternative prior-receipt sense
                 And(rec[i],starts,bank[i]), # 98(2)
                 notice[i],prior[i],cash[i],veteran[i], # other routes in report
                 And(prior[i],Or(work[i],work[j]))]
def test(msg,extra,want=unsat,complete=True): ask(msg, want, *(facts+rules+(rows if complete else [])+extra))
for mode in (True,False):
    for who in (0,1):
        test('raw rent, halve='+str(mode)+' winner='+str(who),
             [share==mode,due[who],Not(due[1-who])],sat)
test('automatic change or extension guard possible',[Or(*triggers)])
test('unexpected award, rate or card from raw inputs',
     [Or(due[0]==due[1],*[Or(card[i]!=due[i],totals[i]!=If(due[i],F/2,0)) for i in range(2)])])
# Deliberately drop the requirement that either statutory row fits.
# The fallback half calculation is then hypothetical, not a statutory row.
test('uncovered row if raised without receipt permitted',
     [Not(And(*rows)),Not(rec[0]),Not(rec[1])],sat,False)
done()
