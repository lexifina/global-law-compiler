"""Exact simultaneous truth profiles of small ordered predicates. No legal inference."""
from itertools import product
from fractions import Fraction as Q
from functools import lru_cache
import direct6 as dr, explain37 as ex

def require(b,x):
 if not b:raise ValueError(x)

def collect(t,D,R,flags):
 if type(t)!=tuple:return
 op,*a=t
 if op in ('and','not','or','xor'):
  for x in a:collect(x,D,R,flags)
  return
 require(op in ('=','>','>=','<','<=') and len(a)==2,t)
 if set(dr.free(t))=={'old','new'}:
  require(set(a)=={'old','new'} and D=={'old':'Int','new':'Int'},t)
  flags.add('order');return
 if ('mod','c',Q(100)) in a:
  require(t==('=',('mod','c',Q(100)),Q(0)),t);flags.add('mod')
 dr.cuts(t,D,R)

def cells(A,D):
 roots={k:set()for k in D};flags=set()
 for t in A:collect(t,D,roots,flags)
 grid={k:dr.points(s,roots[k]) for k,s in D.items()}
 if 'order'in flags:
  ends=set.union(*roots.values()) or {Q(0)}
  require(all(x.denominator==1 for x in ends),ends)
  grid=dict.fromkeys(D,sorted({int(x)+i for x in ends for i in range(-2,3)}))
 if 'mod'in flags:
  require(D=={'c':'Int'},D)
  grid['c']=sorted({v for x in grid['c'] for v in (x,x-1,x+1,x-x%100,x+(-x)%100)})
 for row in product(*grid.values()):yield dict(zip(grid,row))

def text(e):return {k:str(v) for k,v in e.items()}
def mask(A,e):
 z=[dr.calc6(t,e) for t in A];require(all(type(v)is bool for v in z),z)
 return sum(1<<j for j,v in enumerate(z) if v)

# Include repr so True/1 and False/0 cannot alias in a Python hash key.
def profile(A,D):return _profile(repr(A),tuple(sorted(D.items())),tuple(A))
@lru_cache(None)
def _profile(key,decl,A):
 M={};n=0
 for e in cells(A,dict(decl)):
  m=mask(A,e);M.setdefault(m,text(e));n+=1
 return M,n

def inspect(A,D,e):
 M,n=profile(A,D);U=(1<<len(A))-1
 # Clause reversal is a clean twin. Retain bit positions in source order.
 B=list(reversed(A));rev,_=profile(B,D)
 require({int(f'{x:0{len(A)}b}'[::-1],2) for x in rev}==set(M),'reverse')
 bits=lambda i:ex.listbits(i,A)
 def wit(i):return next((v for m,v in M.items() if i&m==i),None)
 def status(i):return 'sat' if wit(i)!=None else 'unsat'
 F=sum(1<<j for j in e['facts']);require(F&U==F,F)
 drops=[status(U^(1<<i)) for i in range(len(A))]
 for k,v in [('r',status(U)),('box',status(F)),('goal',status(U^F)),('drops',drops)]:
  require(e[k]==v,(k,e[k],v,A))
 cores=ex.minima([x for x in ex.powers(len(A)) if wit(x)==None]); cores=[bits(x) for x in cores]
 core=sum(1<<int(i.split('_')[1]) for i in e['core'])
 require(not core and status(U)=='sat' or core and core&U==core and status(core)=='unsat',core)
 repairs=[dict(delete=bits(i),witness=M[U^i])for i in ex.minima({U^x for x in M})]
 edits=[]
 for j in range(len(A)):
  x=U^(1<<j);new=M.get(x);old=M.get(U)
  edits.append(dict(clause=j,dropped=drops[j],drop_adds=new,negated_sat=new!=None,
                    negation_killed_at=old if old!=None else new))
 return dict(probes=n,masks=M,reverse=True,fact_mask=F,cores=cores,corrections=repairs,
             edits=edits,full=M.get(U),background=wit(F),rest=wit(U^F))

def moves(t,path=()):
 if type(t)is Q:
  for i in [1,-1]:yield path,t,t+i,t+i
 if type(t)is tuple and t[0] not in ('mod','*'):
  for j,x in enumerate(t[1:],1):
   for p,a,b,y in moves(x,path+(j,)):yield p,a,b,t[:j]+(y,)+t[j+1:]

def diff(A,B,D):
 M,n=profile(list(A)+list(B),D);L=(1<<len(A))-1;T=((1<<len(B))-1)<<len(A)
 for m,w in M.items():
  x=m&L==L;y=m&T==T
  if x!=y:
   case=', '.join(k+'='+v for k,v in w.items())
   return dict(input=w,before=x,after=y,plain=f'At {case}, the original '+('accepts and the variant rejects.' if x else 'rejects and the variant accepts.'))
 return None

def attack(A,D):
 M,_=profile(A,D);best=None;count=0
 for p,a,b,T in moves(('and',*A)):
  count+=1; B=list(T[1:]);w=diff(A,B,D)
  after=(1<<len(B))-1 in profile(B,D)[0];before=(1<<len(A))-1 in M
  if best==None or w:
   best=dict(path=p,was=str(a),now=str(b),sat_before=before,sat_after=after,separation=w)
  if w:break
 require(best!=None,A);best['trials']=count;return best
