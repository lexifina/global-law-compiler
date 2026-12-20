"""Enumerate marks and probe subsets independently on a signed grid."""
import itertools as it,collections as C
from joint_impossible1 import region,probes
assert __debug__
D=range(-3,4);l,h=D[0],D[-1];checks=groups=0
for point,first in it.product([True,False],repeat=2):
 def output(a,b):return frozenset(x for x in D if (x==a if point else x>=a) and x<=b)
 pairs=[]
 for a,b,t in it.product(D,repeat=3):
  S=output(a,b);T=output(a,t) if first else output(t,b)
  if S and not T:pairs.append(S)
 for x,y in it.permutations(D,2):
  hits=C.Counter(S for S in pairs if x in S and y not in S)
  if not hits:continue
  (A,B),n,k=region(l,h,x,y,point,first);groups+=1
  assert n==sum(hits.values()) and k==len(hits) and A==min(map(min,hits)) and B==max(map(max,hits))
  for S in hits:
   checks+=1;cert=dict(probes(x,min(S),max(S),A,B));ticks=set(cert)
   def separates(Q):return all(T==S or Q&(S^T) for T in hits)
   assert separates(ticks) and not ticks&{x,y}
   for tick,(u,v) in cert.items():
    assert any(min(T)==u and max(T)==v and S^T=={tick} for T in hits)
   for i in range(len(ticks)+1):
    for t in it.combinations(set(D)-{x,y},i):
     assert separates(set(t))==(ticks==set(t))
print('exact brute force: groups',groups,'support/probe certificates',checks)
