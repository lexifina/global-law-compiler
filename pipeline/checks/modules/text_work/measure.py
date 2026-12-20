"""Balance measured samples across initial and sharpened pilot material; keep tags from both tests."""
import json,gzip,re,collections
from pathlib import Path
D=Path('modules/text_work');J=D.parent/'joint'
s1=json.load(open(D/'sample-pilot.json'));s2=json.load(open(D/'sample-filtered.json'))
def uid(x):return tuple(x[q] for q in 'k part unit prov a'.split())
initial={'na-05':[],'na-12':[0],'na-15':[1],'nb-03':[0,1],'nc-02':list(range(40)),'nc-03':[0,1,2,3,4,6,7,8,9,10,11,15],'nc-06':sorted(set(range(40))-{1,3,5,14,18,19,20,21,24,31}),'nd-04':[],'nd-05':sorted(set(range(40))-{5,10,12,13,14,16,17,18,22,24,29,31,35,36,38,39}),'blank':[14,17],'relic':[]}
refined={'blank':[3,9,11,19,24,30,34,37],'nd-04':[11,12,13,16,27,29,31,35,38],'relic':[]}
panel=[1,2,4,6,8,9,10,12,13,15,*range(19,31),*range(32,62)]
pick=collections.defaultdict(dict)
for name,s,q in [('pilot',s1,initial),('filtered',s2,refined)]:
 for k,ys in q.items():
  for i,x in enumerate(s.get(k,[])):pick[k].setdefault(uid(x),{})[name]=i in ys
for i,x in enumerate(map(json.loads,gzip.open(D/'text.panel0.jsonl.gz'))):
 assert (i<30)==(x['level']=='other_docs')
 pick[x['k']].setdefault(uid(x),{})['add' if i<30 else 'joined']=i in panel
filters={uid(x) for x in map(json.loads,gzip.open(J/'text.filtered.jsonl.gz'))};sizes=collections.Counter(k[0] for k in filters)
ans={}
for k,b in sorted(pick.items()):
 meta=ans[k]=dict(filteredPilot=sizes[k]);hs=[k for k,v in b.items() if len(set(v.values()))>1];meta['conflicts']=len(hs)
 for name in ('pilot','filtered','add','joined'):
  q=[int(v[name]) for v in b.values() if name in v];
  if q:meta[name+'Sample']=dict(read=len(q),positive=sum(q))
 sub=[v for i,v in b.items() if any(a in v for a in ['pilot','filtered','add'])]
 meta['uniqueReviewed']=len(sub);meta['uniquePreliminary']=sum(all(v.values()) for v in sub);meta['keptTested']=len([i for i in b if i in filters]);meta['keptPositive']=sum(all(b[i].values()) for i in b if i in filters)
print(json.dumps({k:{'pilotReview':a} for k,a in ans.items()}))
