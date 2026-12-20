# proof-id: pf-745041a1ab2b
import sys,z3 as z
from wll_z3 import check_sat
seed=int(sys.argv[1]); print(z.get_version_string(),seed)
x=z.Ints('F R FR D FD RD FRD')   # people by counted roles: staff F, representative R, presiding director D
def cnt(b): return sum(v for i,v in enumerate(x,1) if i&b)
f,r,c=cnt(1),cnt(2),cnt(4); n=sum(x)
sp=[v>=0 for v in x]+[c<=1]
def ok(S,Rq,T,dist=False,overlap=True,chair=True):
    dom=sp+[f==S,r==(2*Rq if dist else Rq),n==T]
    if not overlap: dom+= [x[2]==0,x[4]==0,x[5]==0,x[6]==0]
    if not chair: dom+=[c==0]
    res,_=check_sat(dom,show=[],seed=seed,job='improver-27',use_memo=seed==71); return res=='sat'
print('literal 5,2,9 any overlap/chair:',ok(5,2,9))
print('literal T set (overlap, chair):',[T for T in range(0,16) if ok(5,2,T)])
print('literal T set (disjoint):',[T for T in range(0,16) if ok(5,2,T,overlap=False)])
print('distributive ikiser 5,2x2,9 disjoint no chair:',ok(5,2,9,dist=True,overlap=False,chair=False))
print('distributive T set (disjoint):',[T for T in range(0,16) if ok(5,2,T,dist=True,overlap=False)])
print('one-number cures, disjoint: staff',[s for s in range(0,12) if ok(s,2,9,overlap=False)],
      'reps',[q for q in range(0,12) if ok(5,q,9,overlap=False)],'total',[T for T in range(0,16) if ok(5,2,T,overlap=False)])
