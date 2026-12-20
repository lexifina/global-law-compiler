"""proofimp-z3-20261217-1105.
Standalone finite certificates. Same author, not an independent receipt.
"""
import json,sys,itertools
assert __debug__
def get(p):
 with open(p+'.json') as f:return json.load(f)
def pairs(data):return {tuple(x) for x in data}
obs=get('consumers'); panels=get('panels'); totals=get('summary');seen={}
for phase,panel in panels.items():
 sym=(phase=='symmetric');assert panel['sym']==sym
 def key(a,b):return (min(a,b),max(a,b)) if sym else (a,b)
 def row(r):return {key(*ab) for ab in r}
 data=obs[phase] if phase in obs else obs['dev']+obs['test']
 rows=[row(d['args']) for d in data];target=[d['decision'] for d in data]
 K=seen[phase]=set.union(*rows);clean={x for x in K if len(set(x))==1}
 def eval_rows(tab,tests):return [not r.isdisjoint(tab) for r in tests]
 assert eval_rows(clean,rows)==target
 # Necessity: for each forced entry exhibit a row ruling out a reversal.
 negative=pairs(panel['forced_false']);positive=pairs(panel['forced_true'])
 for pair in negative:assert any(pair in r and not b for r,b in zip(rows,target))
 for pair in positive:assert any(r-negative=={pair} and b for r,b in zip(rows,target))
 alt=pairs(panel['alternative_true']);assert alt<=K and eval_rows(alt,rows)==target
 assert alt^clean==K-negative-positive
 solo={k for k in K if eval_rows(clean^{k},rows)==target}
 assert solo==pairs(panel['hidden_alone'])==K-clean-negative
 assert (alt^clean)-solo==pairs(panel['hidden_only_joint'])
 # For every possible directed walk of one or two observed edges, project
 # a clean negative onto solo faults. It must touch at most one cut part.
 cert=panel['certificate'];part={}
 for i,C in enumerate(cert['parts']):
  assert C
  for p in map(tuple,C):assert p not in part;part[p]=i
 assert set(part)==solo-pairs(cert['omit'])
 oriented={q for u in K for q in [u,u[::-1]] if key(*q) in K}
 options=set()
 for a,b in oriented:
  for c in [None]+[z for y,z in oriented if y==b]:
   r=row([(a,b)] if c is None else [(a,b),(b,c)])
   if clean&r or not r&solo:continue
   assert len({part[u] for u in r if u in part})<=1
   options.add(frozenset(r&solo))
 assert len(options)==panel['options']
 plan=panel['probes'];assert sum(-(-len(c)//2) for c in cert['parts'])==len(plan)
 probes=[]
 for t in plan:
  w=t['numbers'];edges=list(map(list,zip(w,w[1:])))
  assert 2<=len(w)<=3 and t['synthetic']['arg']==edges
  r=row(edges);assert r==pairs(t['keys']) and r<=K and not r&clean
  probes.append(r)
 assert set.union(*probes,negative)==K-clean
 assert all(len(r&clean)==1 for r,b in zip(rows,target) if b)
 for j,t in enumerate(plan):
  flip=tuple(t['if_omitted_flip']); assert flip in solo
  assert eval_rows(clean^{flip},rows+probes)==target+[k==j for k in range(len(plan))]
 summary=dict(keys=len(K),users=len(rows),positive=sum(target),calls=sum(len(d['args']) for d in data),
   profiles=len(set(map(frozenset,rows))),forced_false=len(negative),forced_true=len(positive),
   max_hidden=len(clean^alt),hidden_alone=len(solo),hidden_only_joint=len((clean^alt)-solo),extra=len(plan))
 assert totals['consumer'][phase]==summary
 print(phase,'max hidden',len(clean^alt),'min probes',len(plan),'all omissions witnessed')
 if phase=='joint':
  for d in obs['dev']:
   if [19,19] in d['args']:print('example',d,'replacement true',sorted(row(d['args'])&alt));break
ids=open('ids').read().splitlines();ev=list(map(json.loads,open('evidence.jsonl')));ms=list(map(json.loads,open(sys.argv[1])))
assert ids==[e['id'] for e in ev]==[m['original_id'] for m in ms] and len(set(ids))==78
for phase in obs:
 assert pairs(e['background'] for e in ev if phase in e['id'])==seen[phase]
for m in ms:
 assert m['action']=='retire' and m['new_id'] is None and m['before']==m['after'] and m['after']['q']==0
 assert sorted(a['verdict'] for a in m['angles'].values())==['block']*4+['changes needed']
print('78 unchanged decisions; 312 blocks, 78 changes needed')
