# proof-id: pf-850cde1b34a5
"""Ordering, not elapsed time. Compare a real statutory outside-appointment design."""
from z3 import *
import json,hashlib
raw=open('sequence.json','rb').read()
rows=json.loads(raw)
texts={k:t for k,t,*_ in rows}
checks=[('sequence digest',hashlib.sha256(raw).hexdigest()=='ba3448f7f1356040dce8cf824e1d54701052cac7470d5f5a334f51c61ecc29dc'),
 ('five additional hashes',len(rows)==5 and all(hashlib.sha256(t.encode()).hexdigest()==h for k,t,h,*_ in rows)),
 ('order provision','following any election or appointment and before any officer enters on the duties' in texts['code/gov/1360#text']),
 ('express external restoration','shall only fill enough vacancies by appointment or by election to provide the district board with a quorum' in texts['code/gov/1780#text'])]
for label,ok in checks:
    print('PASS' if ok else 'FAIL',label)
    if not ok: raise SystemExit(1)

def run(label,want,*args):
    s=Solver();s.add(*args);r=s.check();print('PASS' if r==want else 'FAIL',label,':',r)
    if r!=want: raise SystemExit(1)
    if r==sat: print('  '+', '.join(f'{x}={s.model()[x]}' for x in sorted(s.model(),key=str)))
# A proposed first successful decision. Stages can share a timestamp in real life;
# rank means logical precedence in the conferral of voting power.
decision,appointment,oath,exercise=Ints('decision appointment oath exercise')
prior,outsider,needed=Ints('preexistingYes externalYes newYes')
base=And(prior>=0,prior<=8,outsider>=0,outsider<=1,needed>=0,needed<=6,
         prior+outsider+needed>=9,decision==0,decision<=appointment,
         Implies(needed>0,exercise<=decision))
ordered=And(appointment<oath,oath<exercise)
run('first successful vote needs an already qualified ninth',unsat,base,ordered,outsider==0)
run('even without oath, power after appointment suffices for deadlock',unsat,base,appointment<exercise,outsider==0)
run('simultaneous exercise and conferral if precedence erased',sat,base,appointment==exercise,outsider==0,needed==1)
run('one previously qualified outside appointee enables ordinary vote',sat,base,ordered,outsider==1,needed==0)
# Counterfactual borrowing §1780 mechanism for a commission of size 14 and quorum 9.
elective,special,request,choose= Bools('elective specialDistrict request chooseAppointment')
aid=And(request,choose,Implies(outsider>0,And(elective,special,request,choose,8+outsider==9)))
run('special district route unavailable to statewide selectors',unsat,base,ordered,aid,Not(elective),Not(special))
run('express district-style repair would suffice',sat,base,ordered,aid,elective,special,needed==0)
