# proof-id: pf-78ad86eef41a
from z3 import *
if get_version_string()!='4.13.4': raise RuntimeError('install -r requirements')
print('Z3',get_version_string())
def check(name,formula,want=unsat):
    s=Solver(); s.add(formula); r=s.check()
    print('PASS' if r==want else 'FAIL',name,r)
    if r!=want: raise RuntimeError(name)

# n: latest AOJ decision number (initial 0), b: last AOJ number reviewed
# by Board (-1 for none), k: latest exhibit serial (initial record 0).
n,b,k,e=Ints('n b k e')
# Cases use a common original entitlement issue; favorable elements conceded.
keys='modern ordinary same form relevant clearLane finalBoard nod direct timelyN timelyS negA negB noRemand'
f={k:Bool(k) for k in keys.split()}
globals().update(f)
def case(**updates):
    return And(*[v==updates.get(key,True) for key,v in f.items()])
def ready(i,j,h): return And(i>=0,j==i-1,h==i)
def appeal(i,j):
    return And(modern,ordinary,clearLane,nod,direct,timelyN,j<i)
def readjudicate(h,x):
    return And(modern,ordinary,same,form,clearLane,finalBoard,x>h,relevant)
# Conditions for the chosen merits-denial path. No reversal of prior order.
def turn(i,j,h,x):
    return And(appeal(i,j),noRemand,negB,readjudicate(h,x),negA)
def carry(c): return And(c,timelyN,timelyS)
base=ready(0,-1,0)
step=turn(n,b,k,e)
check('initial AOJ to Board to fresh AOJ',And(base,case(),turn(0,-1,0,1)),sat)
check('two full turns; two distinct exhibits',And(case(),turn(0,-1,0,1),turn(1,0,1,2),carry(carry(True))),sat)
# Witness choice x=h+1; prior AOJ is now reviewed; next has not been.
post=And(turn(n,b,k,k+1),carry(True),ready(n+1,n,k+1),n+1>n)
check('arbitrary ready state has successor preserving date: counterexample',
      And(case(),ready(n,b,k),Not(post)))
check('including unbounded index: 1000000',And(case(),ready(n,b,k),n==1000000,e==k+1,step),sat)
check('second appeal of identical AOJ decision',And(case(),appeal(n,n)))
check('unchanged record merits turn',And(case(),step,e<=k))
for key in keys.split():
    if key=='timelyS': continue
    check('turn without '+key,And(case(**{key:False}),step))
check('late supplemental still reaches merits',And(case(timelyS=False),step),sat)
check('late supplemental carries original date',And(case(timelyS=False),step,carry(True)))
check('later timely pair restores broken chain',And(case(),step,carry(False)))
check('extra lifetime one-appeal cap: second turn',And(case(),ready(n,b,k),n>=1,step,b<0))
check('extra absolute finality bars merits',And(case(),step,Implies(finalBoard,Not(readjudicate(k,e)))))
check('finite supply exhausted at m',And(case(),step,k==Int('m'),e<=Int('m')))
check('winning exit after Board denial',And(case(negA=False),appeal(n,b),negB,readjudicate(k,e),carry(True)),sat)
# dates are ordered labels, no deadline computation. Ordinary rule only.
start,arose,later=Ints('start arose later')
anchor=If(carry(True),start,later)
effective=If(arose>anchor,arose,anchor)
for late in (False,True):
    check('incorrect anchor when late='+str(late),And(case(timelyS=not late),arose<=start,start<later,
          effective!=(later if late else start)))
