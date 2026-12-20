"""Plain finite grid script with interval pruning. No solver calls.
Can only prove UNSAT if all cells including infinite tails refuted.
"""
from ir import *
from math import inf
# A row is (terms, cap): sum k_i x_i <= cap. Negative literal -f<=-cap-1.
def row(a):
 c=Counter({a.var:1});v=a.value
 if isinstance(v,Var):c[v]-=1;n=0
 elif isinstance(v,Linear):
  n=v.constant
  for k,x in v.terms:c[x]-=k
 else:n=int(v)
 def make(w,e):return ('<=',tuple((k*w,x)for x,k in c.items()if k),w*n-e)
 flags={'>=':(-1,0),'>':(-1,1),'<=':(1,0),'<':(1,1)}
 return AND(make(1,0),make(-1,0)) if a.op=='=' else make(*flags[a.op])
# Keep infinities as sentinels. Even 10**320 + inf would convert to float.
def extreme(r,ts,high=False):
 total=0
 for k,x in ts:
  y=r[x][(k>0)==high]
  if y in (-inf,inf):return inf if high else -inf
  total+=k*y
 return total

def width(t):
 l,h=t
 return inf if l==-inf or h==inf else h-l

def bounds(ranges,f):
 _,ts,b=f
 lo=extreme(ranges,ts)
 if lo>b:return False
 hi=extreme(ranges,ts,True)
 if hi<=b:return True
 return None

def push(r,f,w=True):
 # Narrow intervals only to *necessary* bounds, True if entire box works,
 # False if impossible, None if open. Disjuncts probed on copies.
 if isinstance(f,bool):return f==w
 if f[0]=='not':return push(r,f[1],not w)
 if f[0]=='<=':
  v=bounds(r,f)
  if v is not None:return v==w
  _,ts,b=f
  if not w:ts=[(-k,x) for k,x in ts];b=-b-1
  for k,x in ts:
   minimum=extreme(r,((j,y)for j,y in ts if y!=x))
   if minimum==-inf:continue
   rem=b-minimum
   l,h=r[x];l,h=(l,min(h,rem//k)) if k>0 else (max(l,-(rem//-k)),h)
   if l>h:return False
   r[x]=(l,h)
  return bounds(r,f)==w if bounds(r,f)!=None else None
 if f[0]=='iff':
  a,b=f[1:];return push(r,OR(AND(a,b),AND(NOT(a),NOT(b))),w)
 assert f[0]in ('and','or')
 if (f[0]=='and')==w:
  ok=True
  for a in f[1:]:
   v=push(r,a,w)
   if v is False:return False
   if v is None:ok=None
  return ok
 branches=[]
 for a in f[1:]:
  h=r.copy();v=push(h,a,w)
  if v is True and h==r:return True
  if v is not False:branches.append(h)
 if not branches:return False
 for x in r:r[x]=min(h[x][0]for h in branches),max(h[x][1]for h in branches)
 return None

def grid(p,fs,budget=300):
 def tr(g):
  if isinstance(g,bool):return g
  if isinstance(g,str):return row(p.atoms[g])
  return (g[0],*map(tr,g[1:]))
 source=AND(*fs);f=tr(source);vs=sorted(p.vars(source),key=lambda v:v.key());steps=0
 def point(x,l,h):
  n=max(l,min(0,h));return bool(n)if x.unit=='bool'else n
 def visit(r,d):
  nonlocal steps
  steps+=1
  for _ in range(10):
   old=r.copy();v=push(r,f)
   if v is False:return 'unsat'
   if old==r:break
  env={x:point(x,l,h)for x,(l,h)in r.items()}
  if evaluate(p,source,env):return 'sat'
  free=[x for x in r if r[x][0]!=r[x][1]];assert free
  if d>55 or steps>=budget:return 'unknown'
  x=min(free,key=lambda x:width(r[x]));l,h=r[x]
  m=(l+h)//2 if l!=-inf and h!=inf else env[x];v='unsat'
  for u,w in [(m,m),(l,m-1),(m+1,h)]:
   if u>w:continue
   if steps>=budget:return 'unknown'
   sub=r.copy();sub[x]=u,w;y=visit(sub,d+1)
   if y=='sat':return y
   if y=='unknown':v=y
  return v
 return visit({x:((0,1) if x.unit=='bool'else(-inf,inf))for x in vs},0),steps
