import collections as c, gzip, json,glob
from pathlib import Path as P
r=P('proofs/register');G=c.defaultdict(list)
for path in sorted(r.glob('wide-*.gz')):
 a=path.stem.split('-');G['replay' if 'rep'in a else 'wide'].extend((a[-1],x)for x in map(json.loads,gzip.open(path)))
for n,R in G.items():
 print(n,len(R),c.Counter(x['q']['kind'] for k,x in R),c.Counter(x['q']['kind'] for k,x in R if 'missing'in x),'signals',c.Counter(x['q']['kind'] for k,x in R if x.get('signal')),sum(x.get('hit',0)for k,x in R),'same',sum(x.get('erased')==x['both'][1]for k,x in R if not x.get('missing')))
 if n=='replay':
  for k,x in R:
   if x.get('signal'):print(k,x['id'],x['act'][:30],x['q']['kind'],x['both'],len(x['drop']),len(x['core']),x['edits'])
