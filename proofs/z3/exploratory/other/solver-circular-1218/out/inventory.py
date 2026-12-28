# proof-id: pf-a90f53858d57
# not-a-proof: counts provisions in the collection; no claim about a law
import csv,json,collections
from pathlib import Path
C=collections.Counter
rows=collections.defaultdict(C)
for fn in ['CANDIDATES.tsv','KI.tsv','romance.tsv']:
 for r in csv.DictReader(open(fn),delimiter='\t'):
  nodes=r['cycle'].split(' -> ');assert nodes[0]==nodes[-1] and len(set(nodes))==int(r['nodes'])
  acts={x.split('#')[0] for x in nodes};assert len(acts)==int(r['acts'])
  for a in acts:rows[r['cc'],a]['cycles']+=1
for f,name in [('self','definition'),('eligibility','status')]:
 for line in open('logs/'+f):
  if '\t' not in line:continue
  c,k,*_=line.split('\t');rows[c,k.split('#')[0]][name]+=1
for j,(f,ix) in enumerate([('k',range(35)),('k',[]),('extra',range(14)),('held',[5,10,11,12,13]),('entry_src',[0,1])]):
 r=json.loads(open('provenance.jsonl').readlines()[j]);l=open('logs/'+f).readlines()
 for i,n in enumerate(ix):
  a=json.loads(l[n])[0].split('#')[0];c=r['places'][i]['unit'];rows[c,a]['pinned']+=1
with open('inventory.tsv','w') as o:
 print('country','act_id','cycles','definition_hits','status_hits','pinned_nodes','status','completed_work',sep='\t',file=o)
 for (c,a),v in sorted(rows.items()):
  print(c,a,v['cycles'],v['definition'],v['status'],v['pinned'],'complete','source review' if v['pinned'] else 'candidate screen only',sep='\t',file=o)
print(len(rows),C(c for c,a in rows),sum(x['pinned'] for x in rows.values()))
