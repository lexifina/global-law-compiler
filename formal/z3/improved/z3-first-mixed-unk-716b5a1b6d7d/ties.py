"""Validate the seven cached tied-erasure negatives by finite rank compression."""
from itertools import product
from release import leaves,replace,Q,mask

def ties(A,D,z,wins):
 if z['tied']!='unsat':return None
 def check(t):
  if type(t)!=tuple:return
  assert t[0]in ('<','<=','=','>=','>','and','or','not')
  for child in t[1:]:check(child)
 T=('and',*A);check(T);variables=[k for k in D if D[k]!='Bool'];flags=[k for k in D if D[k]=='Bool']
 assert len({D[k]for k in variables})==1
 occ=list(leaves(T));digits=list(dict.fromkeys(v for _,v in occ));assert all(type(v)==Q for v in digits)
 # Variables and tied literals take ranks in [0,n), allowing all ties and
 # respecting every comparison. Every row realizes such an order and vice versa.
 n=len(variables)+len(digits);assert n<=5
 U=(1<<len(A))-1;visits=0
 for ranks in product(range(n),repeat=len(digits)):
  B=T;rho=dict(zip(digits,ranks))
  for p,x in occ:B=replace(B,p,Q(rho[x]))
  for values in product(range(n),repeat=len(variables)):
   if set(ranks+values)!=set(range(max(ranks+values)+1)):continue
   for bits in product([False,True],repeat=len(flags)):
    env=dict(zip(variables,values));env.update(zip(flags,bits));m=mask(B[1:],env)
    assert m!=U;visits+=1
 # A single successful occurrence release from a repeated value is enough:
 # all the other ties remain enforced, whereas zero releases cannot work.
 if wins:
  i=next(j for j in wins if sum(x==occ[j][1] for p,x in occ)>1)
  return dict(ranks=visits,minimum_detach=1,example=i)
 assert z['split']=='unsat' and flags==['special'] and A[3]=='special' and A[1][0:1]==('not',) and A[1][1][0]=='or' and 'special'in A[1][1]
 return dict(ranks=visits,minimum_detach=None,reason='special is required and excluded regardless of numbers')
