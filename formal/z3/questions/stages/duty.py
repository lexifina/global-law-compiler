"""Only after approval, single known bill class, presentation, time basis and readings.
Obligations to perform one of a list of actions in an interval. No early/late response counted.
No-op allowed as factual scenario but fails each obligation. Integer, inclusive. No input I/O."""
from itertools import combinations, chain, product
from random import Random
import time, json, resource, pathlib

# No interval expansion. Answer: a complying response or indexes of a small blocking core.
def timely(acts,days,rows):
 assert acts and rows and days[0]<=days[1]
 best=days[0];limit=days[1];b=u=-1
 ok=set(acts);cut=[]
 for i,(a,l,r) in enumerate(rows):
  assert a and set(a)<=set(acts) and l<=r
  if not ok<=set(a):
   cut.append(i);ok.intersection_update(a)
   if not ok:return 'no',cut
  if best<l:b=i;best=l
  if r<limit:u=i;limit=r
  if limit<best:return 'no',[j for j in (b,u) if j>=0]
 return 'yes',(min(ok),best)

# Is there a factual history distinguishing two effect or performance policies?
# Returns first counterexample, or None. Absence of a reply written 'silence'.
def shift(acts,days,rows,policy):
 def at(a,t):return tuple(a in s and l<=t<=h for s,l,h in rows)
 if policy((False,)*len(rows)):return 'silence'
 first,last=days
 for t in sorted({first}|{k for _,l,r in rows for k in (l,r+1) if first<=k<=last}):
  for a in acts:
   if policy(at(a,t)):return (a,t)

# Independent full finite search. Compare definitions, including cores and early witness.
def brute(acts,days,rows):
 s=[{(a,t) for t in range(l,r+1) for a in allowed} for allowed,l,r in rows]
 k,val=timely(acts,days,rows);m=set(product(acts,range(days[0],days[1]+1)))
 if k=='yes':assert val in m.intersection(*s)
 else:
  assert len(val)<=max(2,len(acts)) and not m.intersection(*(s[j] for j in val))
 # first two rules: is duty breached? can a sign-or-deem default leave passage unsettled?
 # distinguish 1 vs 2 as duty, and as a default if not met (3rd = actual signature)
 tested=[]
 for fn in [lambda x:x[0]!=x[1],lambda x:((not x[0]) or x[2])!=((not x[1]) or x[2]),lambda x:not x[0],lambda x: not(x[2] or not x[0])]:
  ordered=['silence']+sorted(m,key=lambda e:(e[1],e[0]))
  pred=next((p for p in ordered if fn(tuple(p in b for b in s))),None)
  assert shift(acts,days,rows,fn)==pred
  tested.append(int(pred!=None))
 return tested

def lean(acts,days,rows,expected):
 # Verify *existence*, kernel reduction. Not the generator or empirical/legal truth.
 def data(r):return '⟨'+str(r[0])+',('+str(r[1])+','+str(r[2])+')⟩'
 args=f'{acts} {days} ['+', '.join(data(r) for r in rows)+']'
 funcs=['a != b','(!a || c) != (!b || c)','!a','!(c || !a)']
 names=['a,b,_','a,b,c','a,_,_','a,_,c']
 for j in (0,1,2,3):
  fn='(fun v => match v with | '+names[j].replace(',',' :: ')+' :: _ => '+funcs[j]+' | _ => false)'
  yield f'example : scan {args} {fn} = {str(bool(expected[j])).lower()} := by decide'

def trial():
 r=Random(20261216);start=time.process_time();n=500;cnt=[0]*4;examples=['import stages.Choice','open Choice'];day=(-5,5)
 for i in range(n):
  acts=list(range(r.randint(1,5)))
  rows=[]
  for _ in range(r.randint(3,8)):
   choices=r.sample(acts,r.randint(1,len(acts)))
   l=r.randint(-8,6);rows.append((choices,l,r.randint(l,9)))
  res=brute(acts,day,rows)
  cnt=[a+b for a,b in zip(cnt,res)]
  if i<10:examples.extend(lean(acts,day,rows,res))
 print(dict(trials=n,counts=cnt,cpu=time.process_time()-start,peak=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
 return '\n'.join(examples)+'\n'
if __name__=='__main__':
 for n in [3,4,10,25]:
  a=list(range(n));d=(0,10**100);ps=[(a[:i]+a[i+1:],*d) for i in a]
  assert timely(a,d,ps)==('no',a)
  for i in a:assert timely(a,d,ps[:i]+ps[i+1:])==('yes',(i,0))
 # only one reading requires an earlier performance; each deems assent if not performed
 ps=[([0],0,10),([0],0,21),([0],0,21)]
 assert shift([0],(0,21),ps,lambda x:x[0]!=x[1])==(0,11)
 assert shift([0],(0,21),ps,lambda x:(not x[0] or x[2])!=(not x[1] or x[2])) is None
 g=trial();f=pathlib.Path('Deploy.lean')
 if f.exists():assert f.read_text()==g
 else:
  with f.open('x') as h:h.write(g)
