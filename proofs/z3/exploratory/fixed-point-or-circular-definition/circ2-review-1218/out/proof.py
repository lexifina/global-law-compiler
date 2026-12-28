# proof-id: pf-78ad86eef41a
"""United States, 38 U.S.C. sections 5108, 5110, 7104 and 7105: a veteran's claim can go from the agency to the Board and back without end.
Text: 5108(a) "If new and relevant evidence is presented ... the Secretary shall readjudicate the claim"; 7104(b) "Except as provided in section 5108"; 7105 an
appeal to the Board from a decision under 5108; 5110(a) keeps the date of the first application if each step is taken in time.
Encoded: n decisions of the agency, b the last one the Board reviewed, k the last piece of new evidence; one round = appeal, refusal, new evidence, new refusal.
Assumed: a selected path (each decision goes against the claimant, new evidence each time), the modern system, no court appeal, no remand.
The round can be repeated from any state, so there is no number after which it must stop; nothing says that a claimant would do so.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / 'lib'))
import re
import z3 as z
from z3 import *
import claim
from claim import always, control, done, equal

CONTROL = re.compile(r'''a round without|extra |finite supply|unchanged record''')
def ask(label, want, *facts): return claim.check(label, str(want), *facts, control=bool(CONTROL.search(label)))
def check(name,formula,want=unsat): ask(name,want,formula)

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
def one_round(i,j,h,x):
    return And(appeal(i,j),noRemand,negB,readjudicate(h,x),negA)
def carry(c): return And(c,timelyN,timelyS)
base=ready(0,-1,0)
step=one_round(n,b,k,e)
check('initial AOJ to Board to fresh AOJ',And(base,case(),one_round(0,-1,0,1)),sat)
check('two full rounds; two distinct exhibits',And(case(),one_round(0,-1,0,1),one_round(1,0,1,2),carry(carry(True))),sat)
# Witness choice x=h+1; prior AOJ is now reviewed; next has not been.
post=And(one_round(n,b,k,k+1),carry(True),ready(n+1,n,k+1),n+1>n)
check('arbitrary ready state has successor preserving date: counterexample',
      And(case(),ready(n,b,k),Not(post)))
check('including unbounded index: 1000000',And(case(),ready(n,b,k),n==1000000,e==k+1,step),sat)
reviewed=Int('reviewed')                                  # the last decision the Board has reviewed after the first appeal
check('second appeal of identical AOJ decision',And(case(),appeal(n,b),reviewed>=n,appeal(n,reviewed)))
check('unchanged record merits round',And(case(),step,e<=k))
for key in keys.split():
    if key=='timelyS': continue
    check('a round without '+key,And(case(**{key:False}),step))
check('late supplemental still reaches merits',And(case(timelyS=False),step),sat)
check('late supplemental carries original date',And(case(timelyS=False),step,carry(True)))
inTime=Bools('first_N first_S second_N second_S')          # two rounds, each with its two time limits
check('later timely pair restores broken chain',And(case(),step,And(*inTime),Not(And(*inTime[:2]))))
check('two timely rounds keep it',And(case(),step,And(*inTime)),sat)
check('extra lifetime one-appeal cap: second round',And(case(),ready(n,b,k),n>=1,step,b<0))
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
done()
