"""Synthetic diagnostics for deterministic Boolean rings only.
Variable i is input to step i. Check all coordinates, not only the return to node 0.
"""
from pathlib import Path as P
import itertools as it,json,hashlib,sys,collections
from functools import lru_cache
sys.path.insert(0,'../tools')
import plain_circle_a1 as packed
assert __debug__
enc=packed.canonical
D=(0,1)
def machine(steps):
 assert steps
 def col(s,x):
  for key,bit in [('yes',1),('no',0)]:
   if any(lo<=x<=hi for lo,hi in s[key]):return (bit,bit)
  return D if s['otherwise']=='copy' else (1,0)
 return tuple((j,tuple(col(s,x) for x in D)) for j,s in enumerate(steps))

# General case: enumerate the two seeds, propagate once, check closure.
@lru_cache(None)
def walk(m,x):
 states=[]
 for start in D:
  b=start; trace=[]
  for j,(i,rule) in enumerate(m):
   assert i==j
   trace.append(b); b=rule[x][b]
  if b==start:states.append(tuple(trace))
 return tuple(states)

# Test oracle for small diagrams only; imposes all equations simultaneously.
@lru_cache(None)
def oracle(m,x):
 n=len(m);assert 1<=n<=3
 return tuple(row for row in it.product(D,repeat=n)
              if all(row[(j+1)%n]==rule[x][row[i]] for j,(i,rule) in enumerate(m)))

def project(states):return tuple(tuple(sorted({v[0] for v in s})) for s in states)
def globalbit(p):return any(len(s)!=1 for s in p)
def patch(seq,j,value):return seq[:j]+(value,)+seq[j+1:]
def variants(m):
 for j,(i,r) in enumerate(m):
  for src in range(len(m)):
   if src!=i:yield 'wire',f'step {j} read {src}',patch(m,j,(src,r))
  for x in D:
   for t in it.product(D,repeat=2):
    if t!=r[x]:yield 'map',f'step {j} scenario {x} images {t}',patch(m,j,(i,patch(r,x,t)))

def classify(a,b):
 if globalbit(project(a))!=globalbit(project(b)):return 'global'
 if project(a)!=project(b):return 'return_only_needed'
 if a!=b:return 'full_ring_needed'
 return 'equivalent_solutions'

def check_base(steps):
 if not steps:
  assert packed.compute(())==(D,D);return None
 m=machine(steps); a=tuple(walk(m,x) for x in D)
 assert a==tuple(oracle(m,x) for x in D)
 for j in range(len(steps)):
  p=packed.compute(tuple(map(packed.compile_step,steps[j:]+steps[:j])))
  expected=tuple(tuple(sorted({v[j] for v in vs})) for vs in a)
  assert p==expected
  assert all(len(vs)==len(q) for vs,q in zip(a,p))
 return a

def profile(steps):
 a=check_base(steps);m=machine(steps);rows=[]
 for typ,label,u in variants(m):
  b=tuple(oracle(u,x) for x in D); diff=classify(a,b)
  if typ=='map':assert b==tuple(walk(u,x) for x in D)
  # Every removed/new tuple violates precisely the changed local equation.
  for x in D:
   for side,other,model in [(a,b,u),(b,a,m)]:
    for row in set(side[x])-set(other[x]):
     assert sum(row[(j+1)%len(row)]!=r[x][row[i]] for j,(i,r) in enumerate(model))==1
  rows.append(dict(kind=typ,edit=label,result=diff,solutions=b))
 assert len(rows)==len(m)*(6+len(m)-1)
 return dict(solutions=a,mutants=rows)

def main():
 plan=json.loads(P('plan.json').read_bytes()); stats=collections.Counter(); forms={}; links={}
 for k,v in plan.items():
  if v['steps']:
   a=check_base(v['steps']);assert enc(project(a))==enc(v['expected_fixed_points'])
 for line in P('manifest.jsonl').read_text().splitlines():
  m=json.loads(line);i=m['original_id'];ks=[m['variants'][t] for t in ['original','suppliedTwin']]
  for k in ks:
   if k not in forms:forms[k]=profile(plan[k]['steps'])
  s,t=[forms[k]['solutions'] for k in ks];different=[x for x in D if s[x]!=t[x]]
  assert 1 in different
  stats['twins_changed_both']+=len(different)==2
  links[i]=dict(keys=ks,changed_scenarios=different)
  for row in forms[ks[0]]['mutants']:stats[row['kind']+':'+row['result']]+=1
 print(enc(dict(rows=links,profiles=forms,counts=stats)))
if __name__=='__main__':main()
