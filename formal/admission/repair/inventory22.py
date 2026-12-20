"""Historical evidence crosswalk; no producer execution; no gate writes."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):import tally12 as t
from receipts import *
d=t.d
versions=['','2','5','7','8','9','10','15all','16','17','19','19b','20','21','23','24','25']
def load(s):return json.loads(Path(s+'.json').read_text())
def pack(s):return list(map(json.loads,gzip.open(s+'.gz')))
claims=collections.defaultdict(dict)
for v in versions:
 for o in load(('proposal' if v=='24'else 'overlay')+v):
  i=o['id']
  for c in o['clear']:
   need(c in d[i]['codes'].split() and i not in claims[c],'code');claims[c][i]=v or '1'
holds={}
for f in ['verify16','verify22','match17','match21']:
 for x in pack(f):
  i=x['id'];need(i not in holds,'twice');holds[i]=(f,x.get('reason','-'))
for i,r in load('ledger20').items():holds[i]=('ledger20',r)
for i in load('link19')['held']:holds[i]=('link19','historical deck: no verified match to all literal slots')
for i in load('report18')['ids']:
 if not i.endswith(':brRepair'):need(i in t.subset('L008') and i not in claims['L008'],'v18');claims['L008'][i]='18'
remaining={c:t.subset(c)-v.keys()for c,v in claims.items()}
alias={r['id']:r['representative']for r in load('merge13')['rows']if r['id']!=r['representative']}
controls={x['id']:x for x in load('routes14')};need(controls.keys()==t.subset('L003')|t.subset('L004'),'control')
if __name__=='__main__':
 print('claims',[(c,len(v),len(remaining[c]))for c,v in claims.items()]);print('aliases',len(alias),len(alias.keys()^t.subset('L009')))
 for c in ['L014','L008']:
  print(c,collections.Counter(holds[i][0] if i in holds else d[i]['family'].split(':')[0] for i in remaining[c]))
 ids=remaining['L014']-holds.keys();print(collections.Counter((ps[0].split('/')[1],q['doc']['part'])for ps,i,q,_ in targets()if i in ids))
