"""General closed-interval union difference and lock analysis."""
from limits1 import run
from functools import lru_cache
from itertools import product

def pack(r):
 assert set(r)=={'a','b','mode'} and r['mode'] in ('either','a_only')
 return r['mode'],*(tuple(map(tuple,r[k])) for k in 'ab')

def merge(seq):
 out=[]
 for a,b in sorted(seq):
  assert type(a)==type(b)==int and a<=b
  if out and out[-1][1]>=a-1: out[-1]=(out[-1][0],max(b,out[-1][1]))
  else:out.append((a,b))
 return tuple(out)

def difference(l,h,A,B):
 todo=merge((max(a,l),min(b,h)) for a,b in merge(A) if b>=l and a<=h)
 for u,v in merge(B):
  todo=tuple(cell for a,b in todo for cell in run(l,h,a,b,u,v)[0])
 return todo
@lru_cache(None)
def compute(l,h,mode,A,B):
 assert type(l)==type(h)==int and l<=h and mode in ('either','a_only')
 return merge(difference(l,h,A,B)+(difference(l,h,B,A) if mode=='either' else ()))

def at(x,cells):return any(a<=x<=b for a,b in cells)
def label(mode,left,right):return left!=right if mode=='either' else left and not right

def slots(A,B):return {f'{k}{i}_{s}':v for k,cells in zip('ab',(A,B)) for i,p in enumerate(cells) for s,v in zip(['from','to'],p)}

# For an arbitrary integer x, classify all possible cell memberships. A free endpoint
# needs just predecessors/successors of x or a fixed endpoint (possibly outside box).
def options(x,a,b,left,right):
 d={}
 for u,v in ((a,b),(x,x),(x-1,x-1),(x+1,x+1),(a,x),(x,b),(a,x-1),(x+1,b)):
  if u<=v and (not left or u==a) and (not right or v==b):d.setdefault(u<=x<=v,(u,v))
 return d

def possible(x,key,cells,keep):
 z={False:()}
 for i,(u,v) in enumerate(cells):
  opts=options(x,u,v,key+str(i)+'_from' in keep,key+str(i)+'_to' in keep)
  z={m or n:seq+(p,) for m,seq in z.items() for n,p in opts.items()}
 return z

def find(l,h,mode,A,B,keep,refuse):
 # exact for existence of a point with label different from `refuse` at x
 for x in sorted({l,h}|{v+j for v in slots(A,B).values() for j in (-1,0,1) if l<=v+j<=h}):
  xs=possible(x,'a',A,keep);ys=possible(x,'b',B,keep)
  for u,v in product(xs,ys):
   if label(mode,u,v)!=at(x,refuse):return [x,xs[u],ys[v]]

def minimise(profile,held):
 def hit(keep):return find(*profile,keep,())
 keep=set(held);assert hit(keep) is None
 for s in sorted(held):
  if hit(keep-{s}) is None:keep.remove(s)
 cert={s:hit(keep-{s}) for s in sorted(keep)};assert all(cert.values())
 return cert
@lru_cache(None)
def challenge(l,h,mode,A,B,core):
 p=l,h,mode,A,B; names=slots(A,B); fixed=set(names); result=compute(*p)
 def diff(keep):return find(*p,keep,result)
 assert diff(fixed) is None
 # SAT persists by original model after any release. Separately test the full table.
 drops={s:diff(fixed-{s}) for s in names}
 erased=[find(*p,set(),refuse) for refuse in [(),((l,h),)]];assert all(erased)
 return dict(drops=drops,erased=erased,minimum_by_deletion=minimise(p,core) if not result else None)
