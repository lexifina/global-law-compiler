# proof-id: pf-990fef4e0cc9
"""First-claim chain, including infeasible uncovered rows and automatic changes."""
from z3 import *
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
def test(msg,extra,want=unsat,complete=True):
    s=Solver(); s.add(*(facts+rules+(rows if complete else [])+extra))
    result=s.check();print(msg,result)
    if result!=want: raise RuntimeError(msg)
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
