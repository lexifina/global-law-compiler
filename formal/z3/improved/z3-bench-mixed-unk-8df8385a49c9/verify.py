"""retirement invariants, not a scorer."""
import json,sys,copy
from collections import Counter
assert __debug__
rows=list(map(json.loads,open(sys.argv[1])));src=json.load(open('sources.json'))
qs=list(map(json.loads,open('official.jsonl')));ids=open('ids').read().splitlines()

def require(m,q,i,r):
 assert i==r['id']==q['id']==m['original_id'] and m['new_id'] is None and m['status']=='retired'
 assert m['quality_version']==q['version']=='v3' and m['points']==q['points'] and m['evidence']==q['evidence']
 assert q==r['quality'] and q['kind']=='z3' and q['strength']==q['diagnostic']=='timing'
 assert m['gates']=={k:q[k] for k in ('verified','failed')} and q['failed'] and not q['verified']
 assert m['remaining']==q['remaining']==[] and m['original_codes']==q['original']==[]
 assert m['before_q']==q['q']==m['after_q']==0 and q['excellent'] is m['excellent_before'] is m['excellent_after'] is False
 assert m['benchmark_span']==r['span'] and m['benchmark_sha']==r['sha256']
 x=r['workload'];assert all(m[k]==x[k] for k in ('task','method','n','source'))
 assert type(m['plain_prediction']) is bool
 if x['rc']==0:assert m['measured'] is m['plain_prediction'] is (x['result']=='true')
 else:assert x['rc']==-24 and m['measured'] is None
 assert m['why'] and m['change'] and all(m['review'][k][0]=='block' for k in ('scope','faithfulness','reuse','generality'))
 assert m['review']['robustness'][0]=='changes needed' and all(m['probe'][k] for k in ('replay','necessity','clean','fault'))

tests=Counter()
for m,q,i,r in zip(rows,qs,ids,src['rows'],strict=True):
 require(m,q,i,r)
 attacks=[('original_id','forged'),('new_id',i),('gates.failed',[]),('points.binding',1),('after_q',80),('excellent_after',True),('evidence',''),('measured',not m['measured'])]
 for path,value in attacks:
  fake=copy.deepcopy(m);o=fake
  *keys,name=path.split('.')
  for k in keys:o=o[k]
  o[name]=value
  try:require(fake,q,i,r)
  except AssertionError:tests[path]+=1
  else:raise ValueError((path,i))
assert len(rows)==len(set(ids))==85 and len(tests)==8 and set(tests.values())=={85}
assert Counter(r['measured'] for r in rows)==Counter({True:41,False:34,None:10})
print('v3: 85 timing retirements Q0 unchanged; 680 manifest mutations rejected; replay matched 41 true + 34 false; 10 timeout results left unknown')
