"""Recover concrete positive controls for cached single-occurrence relaxations.
Search finite candidate edits. Failure is NOT evidence of impossibility."""
from first_profile1 import Q,profile,text,dr,mask

def leaves(t,p=()):
 if type(t)==Q or type(t)==bool:yield p,t
 if type(t)==tuple:
  for i,x in enumerate(t[1:],1):yield from leaves(x,p+(i,))

def replace(t,p,v):
 if not p:return v
 i=p[0];return t[:i]+(replace(t[i],p[1:],v),)+t[i+1:]

def release(A,D,z):
 T=('and',*A);pairs=list(leaves(T));slots=[('slot_'+str(j)+' == '+str(x) if type(x)==bool else str(x)+' == slot_'+str(j)) for j,(p,x) in enumerate(pairs)]
 assert slots==z['slots'] and len(slots)==len(z['drop'])
 wins={};constants={a for p,a in pairs if type(a)==Q};changed=[i for i,v in enumerate(z['drop'])if v!=z['status']]
 for i in changed:
  assert z['status']=='unsat' and z['drop'][i]=='sat'
  path,x=pairs[i];assert type(x)==Q
  # Use integral replacement values, including for Real cuts. Only a witness sought.
  trials={v+h for v in constants for h in (-1,0,1)} -{x}
  if "mod" in repr(T):trials.update([x-T[-1][1][-1],x+T[-1][1][-1]])
  for y in sorted(trials,key=lambda v:(abs(x-v),v)):
   if y.denominator!=1:continue
   B=replace(T,path,y)[1:];m=(1<<len(B))-1
   if 'mod' in repr(B) and path[0]==len(B):
    if B[-1][1][-1]<=0:continue
    w=next((text({'c':i}) for i in sorted(int(c)+j for c in constants for j in (-1,1)) if dr.calc6(B[-1],{'c':i}) and mask(B,{'c':i})==m),None)
   else:w=profile(B,D)[0].get(m)
   if w!=None:
    env={k:({'True':True,'False':False}[v] if D[k]=='Bool' else Q(v)) for k,v in w.items()}
    assert mask(A,env)!=m and mask(B,env)==m and all(D[k]!='Int' or v.denominator==1 for k,v in env.items())
    wins[i]=dict(path=path,old=str(x),replacement=str(y),input=w,plain=f'Only occurrence {i} changes from {x} to {y}. With '+', '.join(k+'='+v for k,v in w.items())+', all clauses now hold; the original fails here.')
    break
  assert i in wins,(i,path,T)
 return wins
