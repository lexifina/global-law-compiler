# 20261217-1800. Frozen syntax only.
from inputs import *
from leaves import Q,replace,leaves
from functools import lru_cache
import first_profile1 as fp

def terms(i):
 t,D=ex.language(rows[i]); A=[]
 for a in dr.parts(t):
  if type(a)==tuple and a[0] in ("<=","<",">",">="):
   A.extend((a[0],u,v) for u,v in zip(a[1:],a[2:]))
  else:A.append(a)
 return tuple(A),D

def coupled(D):return set(D) in ({"v","x"},{"r","a","x"})
neg={"<":">=",">=":"<",">":"<=","<=":">"}
def inv(t):return (neg[t[0]],*t[1:])
def check(A,D):
 if coupled(D):
  yes,_,w,_=dr.graph(("and",*A),D)
  if yes:return fp.text(w)
 else:return masks(A,D).get((1<<len(A))-1)

def masks(A,D):return build(repr(A),tuple(sorted(D.items())),tuple(A))
@lru_cache(None)
def build(key,decl,A):
 D=dict(decl)
 if coupled(D):
  out={}
  for m in ex.powers(len(A)):
   y=check(tuple(a if m>>i&1 else inv(a) for i,a in enumerate(A)),D)
   if y:out[m]=y
  return out
 if set(D.values())=={"Bool"}:
  out={}
  for v in dr.product([False,True],repeat=len(D)):
   env=dict(zip(D,v));out.setdefault(fp.mask(A,env),fp.text(env))
  return out
 assert D=={"x":"Int"};return fp.profile(A,D)[0]

def sep(A,B,D):
 if coupled(D):
  for k,(p,q) in enumerate(((A,B),(B,A))):
   for a in q:
    if a not in p:
     w=check((*p,inv(a)),D)
     if w:return dict(input=w,before=k==0,after=k!=0)
 else:return fp.diff(A,B,D) if set(D.values())!={"Bool"} else booldiff(A,B,D)

def booldiff(A,B,D):
 for m,w in masks(A+B,D).items():
  a=(1<<len(A))-1;b=((1<<len(B))-1)<<len(A)
  if (m&a==a)!=(m&b==b):return dict(input=w,before=m&a==a,after=m&b==b)

def edit(A,D,z):
 t=("and",*A);L=list(leaves(t));core={int(k[5:]) for k in z["core"]}
 assert z["slots"]==[("slot_"+str(i)+" == "+str(v) if type(v)==bool else str(v)+" == slot_"+str(i)) for i,(p,v) in enumerate(L)]
 assert len(z["drop"])==len(L) and core<=set(range(len(L)))
 out=[]
 for i,(p,x) in enumerate(L):
  variants=[]
  for y in ([not x] if type(x)==bool else [x-1,x+1]):
   B=replace(t,p,y)[1:];w=check(B,D);contrast=sep(A,B,D)
   variants.append(dict(value=str(y),sat=w!=None,witness=w,difference=contrast))
  # Recorded exact free-slot results; validate positives by pinned replay (identity allowed).
  # A negative also requires a recomputed clause conflict outside this slot (inspect).
  ok=z["status"]=="sat" or any(v["sat"] for v in variants)
  assert z["drop"][i]==("sat" if ok else "unsat"),(p,z)
  assert ok or i not in core
  out.append(dict(path=p,slot=i,value=str(x),edited=variants,free=z["drop"][i],in_cached_core=i in core))
 return out

def inspect(i,twin):
 A,D=terms(i);B,E=terms(twin);assert D==E
 e=json.loads(rows[i]["evidence"]);z,=e["double"];M=masks(A,D);U=(1<<len(A))-1
 F=sum(1<<j for j in e["facts"]);assert F&U==F
 def get(m):return next((w for k,w in M.items() if m&k==m),None)
 def status(m):return "sat" if get(m) else "unsat"
 assert get(F) and e["box"]==status(F) and e["goal"]==status(F^U)
 assert e["r"]==z["status"]==z["second"]==status(U)
 assert {int(f"{m:0{len(A)}b}"[::-1],2) for m in masks(A[::-1],D)}==set(M)
 cores=[ex.listbits(c,A) for c in ex.minima([m for m in ex.powers(len(A)) if get(m)==None])]
 assert not e["core"] and not cores or sorted(int(s[4:]) for s in e["core"]) in cores
 changes=[]
 for j,a in enumerate(A):
  k=U^(1<<j);assert status(k)==e["drops"][j]
  changes.append(dict(atom=j,dropped=status(k),added=M.get(k),negated_sat=k in M,removed=M.get(U)))
 assert len(changes)==len(e["drops"])
 contrast=sep(A,B,D);assert contrast
 c=", ".join(k+"="+v for k,v in contrast["input"].items());pos=contrast["before"]
 words="At "+c+", "+(i if pos else twin)+" accepts and "+(twin if pos else i)+" rejects."
 slots=edit(A,D,z)
 for u in slots:
  if u['free']=='unsat':
   u['independent_conflict']=next(c for c in cores if u['path'][0]-1 not in c)
 if slots and get(U)==None:
  k,r=next((u['slot'],v) for u in slots for v in u['edited'] if v['sat'])
  erased=dict(keep_other_assignments=True,slot=k,change=r['value'],witness=r['witness'])
 else:erased=dict(identity=get(U),no_slots=not slots)
 assert z['erased'][0]==('sat' if slots else status(U))
 return dict(id=i,twin=twin,type=D,atoms=list(map(repr,A)),masks=M,background=get(F),facts=e["facts"],rest=get(F^U),cores=cores,edits=changes,slots=slots,free_all=erased,cached_erased=z["erased"],status=status(U),contrast=contrast,words=words,full=get(U),flip=(get(U)!=None)!=(check(B,D)!=None))
