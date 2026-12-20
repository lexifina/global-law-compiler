"""Audit the joins and set arithmetic, not the proofs, on the frozen universe."""
from tiers import base,need
from pathlib import Path
from collections import Counter,defaultdict
import json,gzip

def grouped(ids):return dict(sorted(Counter(d[i]['family'].split(':')[0]for i in ids).items()))
def subset(c):return {i for i,x in d.items() if c in x['codes'].split()}
def idx(rows):
 m={}
 for x in rows:
  i=x['id'];need(i in d and i not in m,'bad id');m[i]=x
 return m
def packet(f):
 with gzip.open(f+'.gz')as stream:return idx(map(json.loads,stream))

d={x['id']:x for x in base()};need(len(d)==10467,'universe');rows={i for i,x in d.items() if x['kind']=='Z3'};need(len(rows)==10129,'universe-z3')
acc=defaultdict(set);report={}
for n in [1,2,5,7,8,9,10]:
 overlay=idx(json.loads(Path(f'overlay{n if n>1 else ""}.json').read_text()));v=Counter()
 for i,x in overlay.items():
  need(i in rows and not (x['search'] or x['used']),'scope')
  for c in x['clear']:
   need(c in d[i]['codes'].split() and i not in acc[c],'code')
   acc[c].add(i);v[c]+=1
 report[f'v{n}']=dict(v)
for c,k in [('L018',3899),('L014',3254),('L008',12)]:
 old=subset(c);need(len(acc[c])==k,c)
 report[c]=dict(frozen=len(old),proposed=k,remaining=len(old)-k,remaining_categories=grouped(old-acc[c]))
p,r,q=map(packet,['plain','route4','direct6']);both=r.keys()&q.keys();union=r.keys()|q.keys();hold=subset('L004')
need(len(p)==4970 and set(p)==subset('L017') and set(p)<=set(r),'L017')
for name,m in zip(['plain','route4','direct6'],[p,r,q]):
 for i,x in m.items():
  need(i in rows and d[i]['family']==x['family'],'family')
  if 'count' in x:need(x['count']==('withheld' if i in hold else 'plain'),'hold')
  if i in r:
   need(x['statement_sha']==r[i]['statement_sha'],'different inputs')
   if name=='direct6' and x['family'].startswith('nation:'):
    need(x['reported']==r[i]['query'] and (x['reported']=='sat') is r[i]['reported'],'different answers')
   else:need(x['reported'] is r[i]['reported'],'different answers')
   if name=='plain':need(x['query']==r[i]['query'],'different queries')
   if i in both: need([r[i]['query']]==q[i]['status'],'status')
need(len(r)==9239 and len(q)==711 and len(both)==60 and len(union)==9890,'union')
need(rows-union=={i for i in rows if d[i]['grade']=='benchmark'},'remainder')
need(len(hold)==269 and hold<=r.keys() and len(hold&p.keys())==204,'quarantine')
report['direct']=dict(frozen_L017=len(p),withheld_L017=len(p.keys()&hold),route4=len(r),direct6=len(q),overlap=grouped(both),union=len(union),withheld=len(hold),not_withheld=len(union-hold),benchmark=grouped(rows-union))
print(json.dumps(report,sort_keys=True,indent=2))
