"""Method P: signed tables plus total size across first inputs and a reference bit.
Precondition: ordered singleton-only baseline, split and equal once each.
"""
import sys,json
assert __debug__
for line in sys.stdin:
 t,l,h,before,after=json.loads(line)
 def member(side,x):return any(a<=x<=b for a,b in side)
 def describe(pair):
  a,b=pair;u=[x for x in range(l,h+1) if member(a,x)];v=[x for x in range(l,h+1) if member(b,x)]
  return sorted(set(u)-set(v)),sorted(set(v)-set(u)),len(u)
 equal,=[j for j,pair in enumerate(before) if pair[0]==pair[1]]
 p=before[equal][0][0][0];assert l<=p<=h
 old,new=(list(map(describe,z)) for z in (before,after))
 assert all(len(side)==1 and side[0][0]==side[0][1] and l<=side[0][0]<=h for pair in before for side in pair)
 lost=[str(j) for j in range(2) if old[j][:2]!=new[j][:2]]
 if sum(s[2] for s in new)!=2:lost.append('mass')
 if not member(after[equal][0],p):lost.append('anchor')
 print(json.dumps([t,lost]))
