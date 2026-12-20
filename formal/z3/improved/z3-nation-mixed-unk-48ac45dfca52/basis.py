"""Joint panel for the historical deck. No assumptions about shared legal units.
Shared predicate inputs only within a declared sort/name signature.
"""
from attack import *
from itertools import product

def cells(S,D):
 if coupled(D):
  # Feasible sign cells of a difference-bound arrangement. Keep prefix only if SAT.
  def visit(k,P):
   w=check(P,D)
   if not w:return
   if k==len(S):yield {v:Q(x) for v,x in w.items()};return
   for a in [S[k],inv(S[k])]:yield from visit(k+1,P+(a,))
  yield from visit(0,());return
 if set(D.values())=={'Bool'}:
  for bits in product((False,True),repeat=len(D)):yield dict(zip(D,bits))
  return
 yield from fp.cells(S,D)

def pairs(i,p):
 A,D=terms(i);t=('and',*A);U=(1<<len(A))-1
 yield 'swap',A,terms(p['twin'])[0],True
 for u in p['slots']:
  for v in u['edited']:
   z=v['value'];new=z=='True' if z in ('True','False') else Q(z)
   yield 'slot.%d=%s'%(u['slot'],z),A,replace(t,u['path'],new)[1:],v['difference']!=None
 for j,e in enumerate(p['edits']):yield 'drop.%d'%j,A,A[:j]+A[j+1:],bool(e['added'])

def minimum(options):
 # As peer_cover1.cover, pivot on most constrained key. Sets can overlap here.
 allkeys=frozenset().union(*options);use=[e for e in options if not any(e<f for f in options)]
 index={x:[k for k,e in enumerate(use) if x in e]for x in allkeys}
 @lru_cache(None)
 def solve(left):
  if not left:return ()
  x=min(left,key=lambda a:(len(index[a]),a))
  return min(((k,)+solve(left-use[k]) for k in index[x]),key=lambda z:(len(z),z))
 picked=[use[k] for k in solve(allkeys)];assert frozenset().union(*picked)==allkeys
 ans=[]
 for e in picked:
  alone=e-set().union(*(f for f in picked if f!=e));assert alone
  ans.append(dict(input=options[e],separates=sorted(e),lost_if_removed=sorted(alone)))
 # Disjoint supports lower bound, checked against ALL option sets, even dominated ones.
 def pack(k,left):
  if k==len(ans):return ()
  for x in ans[k]['lost_if_removed']:
   support=frozenset(i for i,e in enumerate(options) if x in e)
   if left & support:continue
   tail=pack(k+1,left | support)
   if tail!=None:return (x,)+tail
 packed=pack(0,frozenset()) or ()
 assert all(len(set(packed)&e)<=1 for e in options)
 smaller=[]
 if not packed:
  from itertools import combinations
  sets=list(options);assert len(sets)<=10
  for comb in combinations(range(len(sets)),len(ans)-1):
   smaller.append(dict(indices=comb,missed=min(allkeys-set().union(*(sets[i] for i in comb)))))
 return dict(one_short=smaller,representatives=list(options.values()),disjoint=packed,distinct_sets=len(options),maximal=len(use),distinguishable=len(allkeys),states=solve.cache_info().misses,minimum=len(ans),probes=ans)

def basis(P):
 groups={}
 for i in ids:groups.setdefault(tuple(sorted(P[i]['type'].items())),[]).append(i)
 out={}
 for key,G in groups.items():
  D=dict(key);S={};tests={};yes=set()
  def code(A):
   return sum(1<<k for k in {S.setdefault(repr(a),(len(S),a))[0] for a in A})
  for i in G:
   for name,A,B,ok in pairs(i,P[i]):
    tag=i+'/'+name;tests[tag]=(code(A),code(B))
    if ok:yes.add(tag)
  atoms=tuple(a for k,a in S.values());options={};n=0
  for w in cells(atoms,D):
   m=fp.mask(atoms,w);n+=1
   hit=frozenset(tag for tag,(a,b) in tests.items() if (m&a==a)!=(m&b==b))
   if hit:options.setdefault(hit,fp.text(w))
  assert set().union(*options)==yes
  out[str(key)]=dict(group=G,instances=len(tests),atoms=len(atoms),visited=n,invisible=sorted(tests.keys()-yes),**minimum(options))
 return out
