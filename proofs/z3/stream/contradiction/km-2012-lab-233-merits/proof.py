# proof-id: pf-9ff562abca6e
"""KM art 233. Run with streams/lib/z3 on PYTHONPATH, see prereg/1.md and held for
full quotes by number and the fixed case type. This is status, not exercise."""
from z3 import *
from wll_z3 import check_sat, formula_key_memo
import sys
job='z3s-fo1130z024-191150'
seed=int(sys.argv[1])
due,paid,work,seat,branch,lab,emp,call,meet,hear,file=Ints('due paid work seat branch lab emp call meet hear file')
local,directed,publicPost,individual,inspectorAgreement,certificate,employeeHere,employerHere,courtAgreement,reasoned,jurisdiction,waived=Bools('local directed publicPost individual inspectorAgreement certificate employeeHere employerHere courtAgreement reasoned jurisdiction waived')
# 1,116-117: recent net contractual remuneration after work performed;
# 212-217: nontermination case. Labels denote places and industries, not seat counts.
worker=And(local,directed,due>0,Not(publicPost))
amount=due-paid
award=amount  # full success subdomain (not a mandatory merits result)
trial=And(worker,individual,paid>=0,amount>0,seat==work,lab==branch,emp==branch)
# 219-230: delays in days from registry to summons, then appearance, then hearing.
# Short actual delays also fit 220 after subtracting Sundays/holidays.
process=And(Not(inspectorAgreement),certificate,call>=1,call<=4,meet>=5,meet<=7,
            employeeHere,employerHere,Not(courtAgreement),hear>=1,hear<3*7,reasoned)
# 233-236: sole merits head, adverse award; registry tender days from pronouncement.
# Interior days only, not a rule for computing the last day. No default/joinder.
D=And(trial,process,Not(jurisdiction),award>0,Not(waived),file>=1,file<15)
example=And(due==200000,paid==100000,call==1,meet==7,hear==7,file==1,
            work==0,branch==0)
A=Bool('ordinary_merits_appealable')
# 233 'en premier et dernier ressort, sauf du chef de la compétence ...
# n’excède pas 150. 000 francs' (234 'sans qu’il y ait lieu à appel')
closed=Implies(And(Not(jurisdiction),amount<=150000),Not(A))
# 'Au-dessus de 60.000 francs, les jugements sont susceptibles d’appel ...'
opened=Implies(amount>60000,A)
interval=And(amount>60000,amount<=150000)
def impossible(f):
    return Not(Or(*[substitute(f,(A,BoolVal(b))) for b in [False,True]]))
queries=[('facts',[D,example],'sat'),('whole_band',[D,interval,closed,opened],'unsat'),
 ('wrong_region',[D,Xor(interval,impossible(And(closed,opened)))],'unsat')]
for name,remain in [('delete_first',opened),('delete_second',closed)]:
    queries.extend([(name,[D,example,remain],'sat'),(name+'_any_conflict',[D,impossible(remain)],'unsat')])
for name,q,want in queries:
    key=formula_key_memo(q,'|min=')
    if seed<0: print(key);continue
    status,model=check_sat(q,[due,paid,amount,call,meet,hear,file]+([] if name=='facts' else [A]),
        seed=seed,job=job,use_memo=seed==17)
    print(seed,name,key,status,model);assert status==want
