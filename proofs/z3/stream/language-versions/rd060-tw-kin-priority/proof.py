# proof-id: pf-d7b4ec655718
# Taiwan: satisfaction of written family limb, NOT permission for treatment.
import sys,z3 as z
from wll_z3 import rank_conflict,check_sat
seed=int(sys.argv[1]);z.set_param('smt.random_seed',seed)
A,O,N,X,I=z.And,z.Or,z.Not,z.Xor,z.If
# §8-1(1): spouse, descendants, parents, siblings, grandparents,
# great-grandparents or collateral degree 3, direct affinity degree 1.
# Every person in a class contributes once or not at all. Record counts
# by delivery window; not-yet-delivered letters do not enter the decision.
def counts(k):return z.Ints(' '.join(k+str(i+1) for i in range(7)))
y,n,l,m=map(counts,['yes','no','futureY','futureN'])
raw=y+n+l+m;pop=[sum(r) for r in zip(y,n,l,m)]
d=[a>=0 for a in raw]+[pop[0]<=1,pop[2]<=2]
# Timing standardized: death declaration at 0, decision t before planned R.
# y,n delivered (0,t], l,m after R. No mid-decision changes. All sincere.
t,R,year,declaring,other,price=z.Ints('decision planned year declaring operator consideration')
b=z.Bools('natural ordinaryDeath byTreating hospitalApproved categoryApproved physicianApproved will form card clinical oral')
natural,ordinary,treat,hosp,category,phys,will,form,card,clinical,oral=b
d += [year>=2023,declaring>0,other>0,price>=0,z.Implies(card,form)]
base=[natural,ordinary,treat,hosp,category,phys,declaring!=other,price==0,t>0,t<R]
silent=[N(x) for x in [will,form,card,clinical,oral]]
# No donor expression at all; never conclude a donor's own consent invalid.
g=A(*base,*silent);v=raw+[t,R,year,declaring,other,price]+b
s,lax,mix=rank_conflict(y,n);S=A(g,s);L=A(g,lax)
size=sum(pop);active=sum(I(k>0,1,0) for k in pop);weight=sum((i+1)*k for i,k in enumerate(pop))
# Minimal: number of persons with letters (even future), classes, sum of ranks.
example=[size==2,y[1]==1,n[1]==1,year==2026,t==1,R==2,declaring==1,other==2]
def test(tag,p,want='unsat'):
 a,h=check_sat(d+[p],v,seed=seed,job='z3s-rd060-190550',tag='tw8-1:'+tag,use_memo=seed==17)
 print(tag,a,h if tag=='point' else '');assert a==want
# fixed, lawful case independently of either rule
test('base',A(g,*example),'sat')
test('unopposed',A(S,L,size==1),'sat')
test('region',X(X(S,L),A(g,mix)))
test('reverse',A(S,N(L)))
test('point',A(*example,L,N(S)),'sat')
test('smaller',A(X(S,L),O(size<2,A(size==2,active<1),A(size==2,active==1,weight<4))))
# Delete sentence requiring priority on inconsistent expressions. Retain
# explicit earlier-rank objection to an existing lower writing where applicable.
# Test both contemporaneous letters (one signer) and residual earlier override.
anyone=A(g,sum(y)>0)
prior=A(g,O(*[A(a>0,sum(n[:i])==0) for i,a in enumerate(y)]))
test('deleteConflict',X(prior,L));test('restored',A(*example,prior,N(S)),'sat')
test('deleteAllPriority',X(anyone,A(g,O(*[a>0 for a in y]))))
test('equalBlocks',X(S,A(L,N(mix))))
test('equalAllows',X(O(S,A(g,mix)),L))
test('earlier',A(g,n[0]==1,y[1]==1,N(L),anyone),'sat')
test('late',A(g,m[0]==1,y[1]==1,S),'sat')
# Explicit mutation: remove inconsistency direction. A remaining signed
# override by a higher class still beats a lower signing class, not its peer.
noConflictStrict=A(g,N(z.And(*[O(a==0,sum(n[:i])>0) for i,a in enumerate(y)])))
test('prioritySentenceDeleted',X(noConflictStrict,prior))
# Independently negate each external gate against otherwise attainable case.
for k,q in enumerate(base+silent):
 rest=(base+silent)[:k]+(base+silent)[k+1:]
 test('failedGate'+str(k),A(N(q),*rest,size==1,y[1]==1,N(L)),
      'unsat' if q.eq(N(card)) else 'sat') # card without form impossible
