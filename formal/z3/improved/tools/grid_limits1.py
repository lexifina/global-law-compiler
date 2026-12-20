"""proofimp-z3-20261217-2050
Point predicate test coverage, one ordered interval each, mode either.
Without a distance-invariance guarantee do NOT replace a full table with a grid.
"""
from orders_meet1 import rank
from limits1 import run
from share_window1 import Cache,wire,H
from formal.solver import z,compile_rules
from formal.replay import replay,point
from formal.schema import validate
from itertools import product
from functools import lru_cache
from collections import defaultdict
assert __debug__ and z.get_version_string()=='4.15.4'

def rules(a,b,c,d):return dict(mode='either',a=[[a,b]],b=[[c,d]])
def theory():
 # For x at an endpoint, take x. Otherwise take l or the first tick
 # after the largest endpoint below x, whichever is greater.
 db=Cache(); names='lhabcdx'; l,h,a,b,c,d,x=z.Ints(' '.join(names)); v=(a,b,c,d)
 bg=[l<=x,x<=h,a<=b,c<=d]; cuts=[l,h+1,a,b+1,c,d+1]
 def on_grid(t):
  return z.Or([z.And(l<=m,m<=h+1,t>=m-2,t<=m+1) for m in cuts])
 def pos(t):return [q for n in v for q in [n==t,n<t]]
 y=l
 for n in v:y=z.If(z.And(n<=x,n>=y),z.If(n==x,x,n+1),y)
 # If a=n=x was selected, a later endpoint equal to x leaves y unchanged.
 projection=z.And(y>=l,y<=h,on_grid(y),*[s==t for s,t in zip(pos(x),pos(y))])
 R=rules(*v); orig=compile_rules('limits',R,x); other=compile_rules('limits',R,y)
 assert len(orig)==9 and orig.keys()==other.keys()
 mismatch=z.Or([orig[k]!=other[k] for k in sorted(orig)])
 # Exercise directly extracted symbolic predicate against closed intervals
 # (including cases clipped away), with no supplied expected output bit.
 A=z.And(a<=x,x<=b);B=z.And(c<=x,x<=d)
 full={'branch:a':A,'branch:b':B,'branch:a:0':A,'branch:b:0':B,'both':z.And(A,B),
       'neither':z.Not(z.Or(A,B)),'a_only':z.And(A,z.Not(B)),
       'b_only':z.And(B,z.Not(A)),'hit':z.Xor(A,B)}
 assert orig.keys()==full.keys()
 # Cross-check a genuine omission: sample only at starts of replay cells.
 # Equal intervals 0..1: if an error is restricted to x=b, only x=0 is sampled.
 short=[l==0,h==1,a==0,b==1,c==0,d==1]
 # A point two ticks from start (a metric predicate) may evade even the grid.
 wide=[l==0,h==4,a==0,c==0,b==4,d==4]
 fault=z.Xor(orig['hit'],x==a+2)!=orig['hit']
 tests=[('background',[],'sat'),('projection',[z.Not(projection)],'unsat'),
        ('compiler versus projection',[mismatch],'unsat'),
        ('compiler contract',[z.Or([orig[k]!=full[k] for k in sorted(full)])],'unsat'),
        ('cut misses',short+[x==b,z.And([x!=m for m in cuts])],'sat'),
        ('grid catches',short+[x==b,z.Not(on_grid(x))],'unsat'),
        ('shorter box',[h-l<4,z.Not(on_grid(x))],'unsat'),
        ('distance bug',wide+[fault],'sat'),('grid misses',wide+[fault,on_grid(x)],'unsat'),
        ('clean',wide+[orig['hit']],'unsat')]
 db.section('grid','Int',names,[e.sexpr() for e in bg],[(k,[e.sexpr() for e in es],p) for k,es,p in tests])
 return db

def expands(cells):return {x for i,j in cells for x in range(i,j+1)}
@lru_cache(None)
def table(l,h,a,b,c,d):
 w=a,b,c,d;R=rules(*w);validate('limits',R);assert l<=h
 rs,g=replay('limits',R,(l,h));cuts={m for m in (l,h+1,a,c,b+1,d+1) if l<=m<=h+1}
 assert set(g)=={x for m in cuts for x in range(m-2,m+2) if l<=x<=h}
 D=set(range(l,h+1));A=D&set(range(a,b+1));B=D&set(range(c,d+1))
 model={'branch:a':A,'branch:b':B,'branch:a:0':A,'branch:b:0':B,'both':A&B,
        'neither':D-A-B,'a_only':A-B,'b_only':B-A,'hit':A^B}
 assert {k:expands(v) for k,v in rs.items()}==model
 assert tuple(map(expands,run(l,h,*w)))==(A-B,B-A)
 codes={};obs=[set() for i in range(3)]
 for x in range(l,h+1):
  s=rank((*w,x));expected={k:x in S for k,S in model.items()}
  assert point('limits',R,x)==expected
  if x in cuts:obs[0].add(s)
  if x in g:obs[1].add(s)
  obs[2].add(s);codes.setdefault(s,(x,expected['hit']))
 assert obs[0]<=obs[1]==obs[2]
 return tuple(map(frozenset,obs)),codes,len(g)

def universe():
 return {rank(v) for v in product(range(5),repeat=5) if v[0]<=v[1] and v[2]<=v[3]}

def merge(cases):
 layers=[set(),set(),set()]; counts=[0,0,0]
 for P in sorted(set(cases)):
  (l,h,a,b,c,d)=P;obs,codes,n=table(*P)
  sizes=(sum(l<=x<=h for x in {l,a,b+1,c,d+1}),n,h-l+1)
  for i,S in enumerate(obs):layers[i].update(S);counts[i]+=sizes[i]
 assert layers[0]<=layers[1]==layers[2]
 return dict(boxes=len(set(cases)),ticks=counts,seen=list(map(len,layers)),codes=list(map(sorted,layers)))

def compare(v):
 # Independent code for ties and strict comparisons, not rank normalization.
 return tuple((a>b)-(a<b) for i,a in enumerate(v) for b in v[:i])

def pairwise_panel(cases):
 # Independent samples: reconstruct clipped first-excluded points, use
 # distances instead of range iteration, inspect actual raw coordinates.
 seen=[set() for i in range(3)]
 for P in cases:
  l,h,a,b,c,d=P
  boundaries=[u for u in (l,h+1,a,b+1,c,d+1) if l<=u<=h+1]
  for x in range(l,h+1):
   cmp=compare((a,b,c,d,x))
   if x in boundaries:seen[0].add(cmp)
   if any(-2<=x-u<=1 for u in boundaries):seen[1].add(cmp)
   seen[2].add(cmp)
 return seen

def cards(cases):
 U=universe();assert len(U)==176==len(set(map(compare,U)))
 before=merge(cases);missing=U-set(before['codes'][2]);by=defaultdict(list)
 for s in sorted(missing):by[rank(s[:4])].append(s)
 seeds=[];extra=set()
 for k,ss in sorted(by.items()):
  v=tuple(1+2*int(i) for i in k);P=(0,max(v)+1,*v);extra.add(P)
  obs,codes,n=table(*P)
  assert obs[1]=={s for s in U if rank(s[:4])==k}
  seeds.append(dict(input=P,order=k,lost_if_removed=ss))
 # Plant a localized flip of hit for every five-position order. The
 # comparison-vector reviewer is independent of rank's actual coding.
 after=merge(cases|extra);assert set(after['codes'][2])==U
 witnesses={}
 for P in sorted(cases)+sorted(extra):
  l,h,*w=P;obs,codes,n=table(*P)
  for s,(x,t) in codes.items():
   assert compare(s)==compare([*w,x])
   witnesses.setdefault(s,(P,x,t))
 assert set(witnesses)==U
 reviewed=pairwise_panel(cases); added=pairwise_panel(extra)
 checks={'before':reviewed,'after':[s|t for s,t in zip(reviewed,added)]}
 probes=[]
 for s,(P,x,t) in sorted(witnesses.items()):
  l,h,*w=P; R=rules(*w)
  def bad(u):return point('limits',R,u)['hit'] ^ (compare([*w,u])==compare(s))
  assert bad(x)!=t
  assert (P in extra)==(s in missing)
  row=dict(cell=s,input=P,x=x,truth=t,flip=bad(x),supplement=P in extra)
  for name in ('before','after'):
   panel=before if name=='before' else after
   row[name]=[compare(s) in S for S in checks[name]]
   assert row[name]==[s in S for S in panel['codes']]
  probes.append(row)
 return dict(before=before,after=after,seeds=seeds,flips=probes)

def examples():
 controls=[]
 for h,x in [(1,1),(4,2)]:
  P=(0,h,0,h,0,h);table(*P);R=rules(*P[2:]);rs,g=replay('limits',R,(0,h))
  assert not rs['hit']
  def faulty(u):return point('limits',R,u)['hit'] ^ (u==(R['a'][0][1] if h==1 else R['a'][0][0]+2))
  samples=[[0],sorted(g),list(range(h+1))];hits=[[u for u in T if faulty(u)] for T in samples]
  assert hits==[[],[x] if h==1 else [],[x]]
  controls.append(dict(input=P,samples=samples,hits=hits))
 return controls
