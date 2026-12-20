"""proofimp-z3-20261217-1530. Check the test design certificates."""
from pathlib import Path as P
from itertools import product
from hashlib import sha256
from collections import Counter
import json
assert __debug__
read=lambda s:json.loads(P(s+'.json').read_bytes())
c=read('clamp'); answers=P('clamp.out').read_text().splitlines()
assert c['answer']==sha256(P('clamp.out').read_bytes()).hexdigest()
assert c['stream']==sha256(P('clamp.smt2').read_bytes()).hexdigest()
assert len(c['order'])==len(c['checks'])==len(set(c['order']))==239
assert sum(len(q['users']) for q in c['checks'].values())==255
expect=[c['checks'][h]['expect'] for h in c['order']]
assert answers==expect and Counter(answers)==dict(sat=188,unsat=51)
# Independent row-wise product/count: each observed equilibrium fixes its row;
# each unobserved one excludes the identity word; local experiments fix bits.
count=0;hist=Counter()
for k,q in c['networks'].items():
 S=q['states'];n=len(S[0]);w=q['table'];assert S==[list(t) for t in product([0,1],repeat=n)]
 free,*tests=q['observations'];assert free[0]==[-1,[]]
 acts=[a for a,v in tests];assert len(acts)==(4 if n==2 else 0)
 seen=set();best=100
 for p in q['profiles']:
  subset=p['selected']; key=tuple(acts.index(a) for a in subset)
  assert key==tuple(sorted(set(key))) and key not in seen;seen.add(key)
  ways=1;dist=0
  for i,s in enumerate(S):
   opts=[z for z in S if (s==z)==(s in free[1])]
   for (j,v),out in tests:
    if [j,v] in subset and s[:j]+s[j+1:]==v:
     opts=[z for z in opts if (s[j]==z[j])==(s in out)]
   base=w[i*n:i*n+n];alt=p['example'][i*n:i*n+n]
   assert base in opts and alt in opts
   ways*=len(opts);dist+=max(sum(x!=y for x,y in zip(base,z)) for z in opts)
  assert dist==p['max_edits']==sum(x!=y for x,y in zip(w,p['example']))
  assert ways==p['remaining'];count+=1
  if ways==1:
   best=min(best,len(subset))
   if subset==q['minimum']:assert len(subset)==best
 assert len(seen)==2**len(acts) and len(q['minimum'])==best
 assert any(p['selected']==q['minimum'] and p['remaining']==1 for p in q['profiles'])
 hist[n,q['profiles'][0]['remaining'],q['profiles'][0]['max_edits'],best]+=1
assert hist=={(1,1,0,0):3,(2,27,5,3):2,(2,9,2,4):1}
assert c['counts']=={'visible':36,'hidden':4} and sum(c['uses'].values())==124
assert count==51
print('OK: 51 panel counts and distances via row products; 255 checks indexed by 239 formula hashes, 188 sat 51 unsat')
