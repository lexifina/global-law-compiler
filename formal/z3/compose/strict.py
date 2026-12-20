from gather import held
from run import solve
from ir import *
if __name__=='__main__':
 z=Counter()
 for i,a,d in held():
  p,qs,b,c=solve(a)
  z['before']+=len(d['answers']);z['after']+=len(qs);z['signals']+=sum(x['signal'] for x in qs)
  if not qs:print('abstain',i)
  if i in [13,42,61]:
   print(i,[(x.op,x.value) for x in p.atoms.values() if x.kind=='number'])
 print(z)
