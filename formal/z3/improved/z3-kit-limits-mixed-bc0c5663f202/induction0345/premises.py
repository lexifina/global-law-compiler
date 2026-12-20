"""proofimp-z3-20261217-0345
Find short finite witnesses to satisfiability and to the effect of removing guards.
Does not run a solver or infer an unbounded result from bounded tests.
"""
from itertools import product
from pathlib import Path
from collections import Counter
import sys,json
assert __debug__
rc=json.load(open('cache.json'))['answers'];rows=[]
coverage={r['label'] for r in rc.values() if r['answer']=='unsat'}
def test(name,variables,names,relation):
 coverage.remove(name);guards=names.split();assert guards
 seen={}
 for tup in product([0,1,-1,2],repeat=len(variables)):
  bits,claim=relation(*tup);assert len(bits)==len(guards)
  missing=[k for k,b in zip(guards,bits) if not b]
  if not missing:
   assert claim;seen.setdefault('all-hold',dict(zip(variables,tup)))
  elif len(missing)==1 and not claim:seen.setdefault('remove:'+missing[0],dict(zip(variables,tup)))
 assert len(seen)==len(guards)+1,(name,seen)
 for k,v in seen.items():rows.append([name,k,v])
test('merge-step','abcdx','start-order',lambda a,b,c,d,x:([a<=c],b<c-1 or (a<=x<=max(b,d))==((a<=x<=b) or (c<=x<=d))))
test('range-advance','bc','not-touching',lambda b,c:([b<c-1],b+1<c))
test('valid-join','abd','first-ordered',lambda a,b,d:([a<=b],a<=max(b,d)))
test('clip-ordered','ablh','cell-ordered box-ordered meets-low meets-high',lambda a,b,l,h:([a<=b,l<=h,b>=l,a<=h],max(a,l)<=min(b,h)))
test('first-start','abx','ordered at-start',lambda a,b,x:([a<=b,x==a],a<=x<=b))
test('event-indicator','abx','ordered',lambda a,b,x:([a<=b],int(a<=x)-int(b+1<=x)==int(a<=x<=b)))
test('event-union','cd','subtotal-nonnegative next-nonnegative',lambda c,d:([c>=0,d>=0],(c+d>0)==(c>0 or d>0)))
test('event-gap','axcd','ascending no-start no-after-end',lambda a,x,c,d:([a<=x,not a<c<=x,not a<d+1<=x],(c<=a<=d)==(c<=x<=d)))
assert coverage=={'clip','empty-and-initial','clip-append','inner-append','outer-append','select-mode','event-code'}
for k in sorted(coverage):rows.append([k,'unconditional',{}])
data=b''.join((json.dumps(r,sort_keys=True)+'\n').encode() for r in rows);p=Path('premises.jsonl')
if sys.argv[1]=='stage':
 with p.open('xb') as f:f.write(data)
assert p.read_bytes()==data
print('Checks by premise type',dict(Counter(k.split(':')[0] for _,k,_ in rows)))
