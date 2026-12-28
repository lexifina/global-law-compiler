# proof-id: pf-804ac488e782
"""Germany, works council elected by single votes in small establishments: do two refusals ever break the reserved seats, or does their order matter?
Text: Works Constitution Act 9 (3 or 5 seats), 15(2); Election Regulation 5 (seats reserved for the sex in the minority), 22: reserved seats first, then the others by votes;
23(2): who declines is followed by the person with the next most votes, of the same sex if the reserved seats would otherwise be lost.
Encoded: 21 to 100 electors, seven candidates with different numbers of votes, any of them of the minority sex, two of the elected decline one after the other.
Found: never; and after each refusal the council is the one a fresh allocation among those left would give. In contrast to list.py.
Proved for any number of candidates, seats and reserved seats in proofs/lean/lib/WllLemmas/ReplacementOrder.lean (order_irrelevant, slate_refuse, reserved_kept).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
import re
import z3 as z
from z3 import *
import claim
from claim import always, control, done, equal

CONTROL = re.compile(r'''planted fault''')
def ask(label, want, *facts): return claim.check(label, str(want), *facts, control=bool(CONTROL.search(label)))
def Or(*a, _or=z.Or): return _or(*a) if a else BoolVal(False)          # the second solver reads neither an empty disjunction nor a sum of one
def And(*a, _and=z.And): return _and(*a) if a else BoolVal(True)
def Sum(a, _sum=z.Sum): return _sum(list(a) + [IntVal(0), IntVal(0)])
S = []
N, F, M, Q, V = Ints('staff minority seats reserved voters')
C=range(7); f=[Bool('minor'+str(i)) for i in C]; v=[Int('votes'+str(i)) for i in C]
a,b=Ints('firstRefusal secondRefusal'); count=lambda bs:Sum([If(x,1,0) for x in bs]); total=lambda w:count([And(x,y) for x,y in zip(w,f)])
# B7 permanent own staff, uniform minimum age and service, no disqualifications
S += [N >= 21, N <= 100, F > 0, 2*F < N, M == If(N <= 50, 3, 5), count(f) <= F, 7 - count(f) <= N - F]
# W5 count minority quotients strictly among top M, exclude cross ties
for i in range(1,6):
 for j in range(1,6): S.append(F*j != (N-F)*i)
S.append(Q == count([And(i<=M,F*(M-i+1)>(N-F)*i) for i in range(1,6)]))
S += [V <= N, V >= 1, Sum(v) == V, v[-1] > 0] + [v[i] > v[i+1] for i in range(6)]
# W22 reserve then fill open seats
alloc=lambda pool: [And(x,count([And(pool[j],f[j]) for j in range(i)])<Q,f[i]) for i,x in enumerate(pool)]
def slate(pool):
 r=alloc(pool);return [And(pool[i],Or(r[i],count([And(pool[j],Not(r[j])) for j in range(i)])<M-count(r))) for i in C]
w=slate([True]*7)
# W17 timely refusals, no other refusals
S += [a >= 0, a < 7, b >= 0, b < 7, a != b, Or(*[And(a==i,w[i]) for i in C]), Or(*[And(b==i,w[i]) for i in C])]
# W23
free=lambda *gone:[And(*[x!=i for x in gone]) for i in C]
def step(old,x,*gone):
 keep=[And(old[i],i!=x) for i in C]; avail=[And(h,Not(o)) for h,o in zip(free(x,*gone),old)]
 need=And(total(keep)<Q,total(avail)>0,Or(*[And(i==x,f[i]) for i in C]))
 ok=[And(avail[i],Or(Not(need),f[i])) for i in C]
 return [Or(keep[i],And(ok[i],Not(Or(*ok[:i])))) for i in C]
u=step(w,a); z=step(u,b,a); rev=step(step(w,b),a,b)
# B15 minimum where achievable
valid=lambda x,p: And(count(x)==M,total(x)>=If(total(p)<Q,total(p),Q),*[Implies(i,j) for i,j in zip(x,p)])
diff=lambda x,y:Or(*[i!=j for i,j in zip(x,y)])
ask('an election with these facts, one of the minority elected and declining', sat, S, Q >= 1, Or(*[And(a==i,f[i]) for i in C]))
ask('number of members, eligibility and reserved seats hold at every stage', unsat, S, Not(And(valid(w,free()),valid(u,free(a)),valid(z,free(a,b)))))
ask('the order of two refusals never changes who serves', unsat, S, diff(z,rev))
ask('the council is always the one a fresh allocation among those left would give', unsat, S, Or(diff(u,slate(free(a))),diff(z,slate(free(a,b)))))
ask('planted fault: replacing by votes alone can lose a reserved seat', sat, S, Not(valid([Or(And(w[i], i != a), And(Not(w[i]), Not(Or(*[Not(w[j]) for j in range(i)])))) for i in C], free(a))))
done()
