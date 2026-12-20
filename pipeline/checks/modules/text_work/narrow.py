# Decide main metrics from material eligible for review. Keep pre-sieve diagnostics separately.
from pathlib import Path
import sys,json,gzip,collections
sys.path.insert(0,'modules');import joint_guard as jg
D=Path('modules/text_work');J=D.parent/'joint';src=(D/'measure.py').read_text();exec(src[:src.index('pick=')]);seen=collections.defaultdict(dict);held=collections.Counter();results={}
for name,s,q in [('pilot',s1,initial),('filtered',s2,refined)]:
 for k,ys in q.items():
  for i,x in enumerate(s.get(k,[])):
   if jg.reject(x):held[k]+=1;continue
   seen[k][uid(x)]=int(i in ys)
for i,x in enumerate(map(json.loads,gzip.open(D/'text.panel0.jsonl.gz'))):
 if i>=30:break
 if jg.reject(x):held[x['k']]+=1;continue
 seen[x['k']][uid(x)]=int(i in panel)
for k in initial:
 results[k]={'pilotClear':dict(read=len(seen[k]),prelim=sum(seen[k].values()),held=held[k])}
print(json.dumps(results))
