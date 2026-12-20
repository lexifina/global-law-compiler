"""An independent solver-free finite-cutpoint enumeration for the fragment with
constants only (multiplicity, budgets, units and third predicates prechecked).
Every truth pattern lies at a constant, just before/after or domain minimum.
For variable-vs-variable comparisons insert up to m distinct representatives per
constant-free cell, m number of distinct variables of same sort. No arithmetic.
This baseline shares extraction and question construction, not Z3 interpretations.
"""
from compose import *
from compare import design,extract,Engine
import time

def satisfy(p,fs,cap=50000):
 f=AND(*fs);vs=sorted(p.vars(f),key=lambda v:v.key());constants={0};ints={v for v in vs if v.unit!='bool'};mixed=False
 for i in leaves(f):
  a=p.atoms[i]
  if type(a.value)==Linear:return 'unknown' # outside pure-order fragment
  if type(a.value)==int:constants.add(a.value)
  if type(a.value)==Var and a.value.unit!='bool':mixed=True
 nums=sorted(constants);w=len(ints) if mixed else 1
 # Domain is all Int. Include negative witnesses (domain constraints are assertions).
 domain=sorted(set(nums)|{k+i for k in nums for i in range(1,w+1)}|{nums[0]-i for i in range(1,w+1)})
 dims=[domain if v in ints else (False,True) for v in vs]
 for i,xs in enumerate(itertools.product(*dims)):
  if i>=cap:return 'unknown'
  if evaluate(p,f,dict(zip(vs,xs))):return 'sat'
 return 'unsat'

def project(p,q):
 want=set().union(*(p.vars(e) for k,e in q.test+q.controls));idx=set()
 while True:
  old=len(want)
  for j,(label,f,_) in enumerate(p.bg):
   if p.vars(f)&want:idx.add(j);want.update(p.vars(f))
  if len(want)==old:break
 return [p.bg[i] for i in sorted(idx)]

def script(p,q):
 bg=project(p,q);base=[f for k,f,o in bg];test=[x for _,x in q.test];pos=satisfy(p,base+test);neg=satisfy(p,base+[NOT(q.f)])
 checks=[satisfy(p,base+[x]) for _,x in q.controls]+[satisfy(p,[f for k,f,o in bg if k!=d]+test) for d in q.remove]
 return pos,neg,('?' if 'unknown' in [pos,neg,*checks] else 'Y' if pos==q.target and all(x=='sat' for x in checks) else 'N')

def paired():
 t1=t2=0;stats=Counter()
 for n,k,b,f,a in design():
  p=extract(a);q,=[q for q in limited(p) if any(p.rules[t].frame=='schedule' for t in q.rules)]
  t=time.monotonic();u,v,ans=script(p,q);t1+=time.monotonic()-t
  t=time.monotonic();z=Engine(p).answer(q);t2+=time.monotonic()-t
  assert (u,v)==(z['positive']['result'],z['negative']['result'])
  stats['YN'[1-b],ans,'NY'[int(z['hit'])]]+=1;print(n,k,b,ans,int(z['hit']))
 print(stats,round(t1,4),round(t2,4))
if __name__=='__main__':paired()
