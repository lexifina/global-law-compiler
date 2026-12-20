"""Independent literal membership and coverage checks."""
import json,gzip,sys,collections as C,hashlib
from pathlib import Path
assert __debug__
ids=Path('ids').read_text().splitlines();assert len(set(ids))==391
assert hashlib.sha256(Path('ids').read_bytes()).hexdigest()=='d44f69e19a836d3b9d196b1e3d4a78feb29b5c1cac239d78a661de8a08cb5cb0'
name=sys.argv[1];rows=lambda f:map(json.loads,open(f));counts=C.Counter();unique=set()
for i,m,s,p,q,t,r,j,k in zip(ids,rows(name),json.load(gzip.open('sources.json.gz'))['rows'],rows('plain.jsonl'),rows('official.jsonl'),open('scope.tsv').read().splitlines()[1:],rows('reviews.jsonl'),rows('joins.jsonl'),rows('key_trials.jsonl'),strict=True):
 assert m['original_id']==i and all(o['id']==i for o in (s,p,q,r,j,k))
 assert t.split('\t')[:4]==[i,s['unit'],'complete','retired'] and m['group']==Path.cwd().name
 assert q['original']==q['remaining']==m['remaining']==['L014','L017'] and {'strength','search','audit'}<=set(q['failed'])
 assert q['version']=='v3' and q['diagnostic']=='plain' and m['before_q']==m['after_q']==0
 assert not m['excellent_after'] and not m['excellent_before'] and not q['excellent'] and m['new_id'] is None
 assert len(r['defects'])==19 and all(r['defects'].values())
 l,h=s['domain'];counts['positions']+=h-l+1
 def eval_rule(rule,claim):
  points=[[],[]]
  for x in range(l,h+1):
   a,b=[any(u<=x<=v for u,v in rule[side]) for side in 'ab']
   if a!=b:points[int(b)].append(x)
  assert points==[[v for lo,hi in cells for v in range(lo,hi+1)] for cells in claim]
  return set(points[0]+points[1])
 a=eval_rule(s['rules'],p['result']);b=eval_rule(s['twin']['rules'],p['historical_twin'])
 assert bool(a)==p['hit']==s['attack']['global_hit']!=bool(b) and s['twin']['x'] in a^b
 assert all((x in a)==v for x,v in s['worked']);counts['worked']+=len(s['worked'])
 counts['items']+=1;counts['hits']+=bool(a);counts['reviews']+=len(r['defects']);unique.add(p['key'])
assert (counts['hits'],len(unique))==(8,161)
print('Direct audit',dict(counts))
