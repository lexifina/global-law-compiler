# proof-id: pf-5bbd0d74f320
"""Germany, works council elected by lists: can a person decline and leave the seat empty although names on the list are free?
Text: Works Constitution Act 15(2) and Election Regulation 5: seats reserved for the sex in the minority; 15(1)-(5): lists share the seats by votes / 1, 2, 3 ...; if the
reserved seats are missing, the last winner gives way to the next person of that sex on the same list; 17(2): who declines is followed by the person named
"in der Reihenfolge nach ihr", of the same sex if the reserved seat would otherwise be lost, with 15(5) nos. 2 to 5 applied correspondingly.
Assumed: "nach ihr" means further down the list only. This is not certain: 15(4) and 15(5) no. 5 may send the seat back to the first name passed over.
Section 25(2) of the Act takes the substitutes of those who leave later "der Reihe nach" from everybody not elected, which speaks for the second reading.
Encoded: 101 to 200 electors, seven seats, two lists of 14 names (the least 6(2) asks for), one reserved seat, any votes without equal quotients, any positions of
the minority, two refusals one after the other. Found: yes on that reading, no if the search starts again at the top of the list.
Proved for any number of lists, names, seats, reserved seats and refusals in proofs/lean/lib/WllLemmas/ListReplacement.lean: filled_down and filled_again (exactly when
a seat is filled), empty_at_every_size, full_again_double (lists twice as long as the council: no seat is lost), reserved_kept, down_plain; order_matters is a case of seven seats.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / 'lib'))
import re
import z3 as z
from z3 import *
import claim
from claim import always, control, done, equal

CONTROL = re.compile(r'''planted fault|starting again''')
def ask(label, want, *facts): return claim.check(label, str(want), *facts, control=bool(CONTROL.search(label)))
def Or(*a, _or=z.Or): return _or(*a) if a else BoolVal(False)          # the second solver reads neither an empty disjunction nor a sum of one
def And(*a, _and=z.And): return _and(*a) if a else BoolVal(True)
def Sum(a, _sum=z.Sum): return _sum(list(a) + [IntVal(0), IntVal(0)])
s = []
n, f, V, A, B = Ints('staff minority voters left right')
s += [n >= 101, n <= 200]; m = 7
C=range(28);x=[Bool('minor'+str(i)) for i in C]; cnt=lambda a:Sum([If(t,1,0) for t in a]);s += [cnt(x) <= f, 28 - cnt(x) <= n - f, V <= n, A + B == V, A > 0, B > 0]
# W5 study only strict one minimum seat
s += [7*f > n-f, 6*f < 2*(n-f), 2*f < n]
# W15 rank quotients, strict; if correction needed only one step
s += [A*i != B*j for i in range(1,8) for j in range(1,8)]
rank=[i+cnt([B*(i+1)>A*j for j in range(1,8)]) for i in range(7)]+[99]*7+[i+cnt([A*(i+1)>B*j for j in range(1,8)]) for i in range(7)]+[99]*7
raw=[r<7 for r in rank]; block=lambda i:range(14*(i//14),14*(i//14+1))
sel=lambda pool:[And(pool[i],Not(Or(*[pool[j] for j in block(i) if j<i]))) for i in C]
minor=lambda w:Or(*[And(x[i],w[i]) for i in C])
last=[Or(*[rank[j]==6 for j in block(i)]) for i in C]
local=Or(*[And(x[i],last[i]) for i in C]);fix=And(Not(minor(raw)),Or(*x))
w=[If(fix,Or(rank[i]<6,And(sel(x)[i],last[i]==local)),raw[i]) for i in C]
# W17 process two separate timely refusals, corresponding transfer for minimum
r,t=Ints('first second');s += [r != t] + [Or(*[And(i==k,w[i]) for i in C]) for k in (r,t)]
def step(old,k,*gone,again=False):
 keep=[And(old[i],i!=k) for i in C];free=[And(Not(old[i]),*[i!=u for u in gone]) for i in C]
 need=And(minor(old),Not(minor(keep)),minor(free))
 same=[And(k>=i//14*14,k<i//14*14+14) for i in C]
 here=Or(*[And(free[i],same[i],x[i],i>k) for i in C])
 eligible=[And(free[i],If(need,And(x[i],If(here,And(same[i],i>k),Not(same[i]))),And(same[i],i>k))) for i in C]
 if again:                                                          # start again at the top of the same list when nobody follows
  none=Not(Or(*eligible)); back=[And(free[i],same[i],Or(Not(need),x[i],Not(Or(*[And(free[j],x[j]) for j in C])))) for i in C]
  eligible=[Or(a,And(none,b)) for a,b in zip(eligible,back)]
 return [Or(a,b) for a,b in zip(keep,sel(eligible))]
u=step(w,r);z=step(u,t,r);rev=step(step(w,t),r,t)
def ok(y,*gone):
 return And(cnt(y)==m,Implies(Or(*[And(x[i],*[i!=k for k in gone]) for i in C]),minor(y)),*[Implies(y[i],i!=k) for i in C for k in gone])
full = lambda y: cnt(y) == m
ask('an election with these facts', sat, s)
ask('before anyone declines all seven seats are filled and the reserved seat is kept', unsat, s, Not(ok(w)))
ask('one refusal can already leave a seat empty', sat, s, Not(full(u)))
ask('and always while free names stand on the same list', unsat, s, Not(full(u)), Not(Or(*[And(i // 14 == r / 14, i != r, Not(w[i])) for i in C])))
u2 = step(w,r,again=True); z2 = step(u2,t,r,again=True)
ask('starting again at the top fills every seat after one refusal and after two', unsat, s, Not(And(full(u2), full(z2))))
ask('the order in which two people decline can change who serves', sat, s, Or(*[a!=b for a,b in zip(z,rev)]))
ask('and it can do so with every seat filled either way', sat, s, full(z), full(rev), Or(*[a!=b for a,b in zip(z,rev)]))
ask('planted fault: a rule that never replaces anyone always leaves a seat empty', unsat, s, full([And(w[i], i != r) for i in C]))
done()
