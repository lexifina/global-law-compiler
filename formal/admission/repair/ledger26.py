"""Read-only historical crosswalk over frozen IDs. NOT CURRENT GATE."""
from inventory22 import *
C=collections.Counter
A={'formal/Juris/Finite.lean:lists_spec'}|{'formal/Juris/Literal.lean:'+k+'_spec'for k in 'omission duplicate jump adjacent'.split()}
M={'formal-wave/wlform-lean/evidence/Resolve.lean:'+k for k in ['indexOk','resolveAll']}
L=load('ledger15');P=load('report18');adr=remaining['L018'];need(adr<=L.keys()and A<=d.keys()and M<=t.subset('L010'),'identity')
need(set(alias)==t.subset('L009')and not alias.keys()&set(alias.values()),'alias')
need(len(A&t.subset('L010'))==1,'L010')
for a,b in alias.items():need(a!=b and d[a]['kind']==d[b]['kind'],'link')
D=load('independent26')
for line in Path('inputs.sha').read_text().splitlines()[2:]:
 sig,f=line.split();need(H(Path(f).read_bytes())==sig,'source changed')
kit={i:q['doc']['part']for _,i,q,_ in targets()if i in remaining['L014'] and i not in holds}
need(C(kit.values())=={'packet':3135,'test':26,'normalized':2},'kit residual')
for i,z in kit.items():holds[i]=('v22 scope',{'packet':'packet: no pairing or comparison','test':'test surrogate','normalized':'normalized preview or heading excluded'}[z])
for f in ['match23','match25']:
 for q in pack(f):
  i=q['id']
  if i in remaining['L014']:holds[i]=(f,q['reason'])
for i,q in load('match24').items():
 if i in remaining['L014']:holds[i]=('match24',q.get('reason',holds[i][1]))
import pyarrow.parquet as pq
ad=REG/'admissions8.parquet';need(H(ad.read_bytes())=='da334eed2e7bb6639d29c43eb2dcf089e94ce1e1f588b58de0d2539dc15ac90f','audit J8 pin')
judge={x['id']:{k:x[k]for k in ['grade','q','codes']}for x in pq.read_table(ad,use_threads=False).to_pylist()}
need(A=={i for i,j in judge.items()if j['grade']=='excellent' and j['q']>=80 and not j['codes']}and len(judge)==8 and judge.keys()<=d.keys(),'J8')
def dispatch(i):
 if i in A:return 'J8'
 if i in alias:return 'merged'
 if i in t.rows:
  if i in t.hold:return 'withheld'
  return 'plain' if i in t.union else 'bench'
 if d[i]['family']=='tests':return 'test'
 return 'no admission'
def reason(c,i):
 if c=='L018':return 'ledger15: '+L[i]['reason']
 if c=='L017':return 'routed: withheld' if i in t.hold else 'routed: plain'
 if c=='L009':return 'removed: alias'
 if c in ('L003','L004'):return 'v14 replacement tests, not retroactive'
 if c=='L010'and i in M:return 'v24 application pending'
 if c=='L010'and i in A:return 'J8 admitted'
 if c in ('L014','L008'):
  if i in holds:return ': '.join(holds[i])
  return {'kit':'packet, test or normalized; no second reading','detect':'v14 replacement tests, not retroactive','tests':'generated test on supplied constants','single_law':'v18 unresolved original figure'}.get(d[i]['family'].split(':')[0],'unread')
 return 'no repair credit'
def cross():
 for i,x in sorted(d.items()):
  codes=x['codes'].split();k=x['kind'];bucket=x['family'] if k=='Z3'else x['family']+' '+i.split(':')[0]
  evidence={c:v[i]for c,v in claims.items()if i in v}
  approved={c for c,v in evidence.items() if (c,v) in (('L018','1'),('L014','2'))}
  if i in A and 'L010'in codes:approved.add('L010')
  r=dict(**x,bucket=bucket,route=dispatch(i),review=judge.get(i),alias=alias.get(i),packets=evidence,credit=sorted(approved),detail={c:reason(c,i)for c in codes if c not in evidence})
  yield r
def validate(data):
 inv=D['inventory'];need(H(Path('base.parquet').read_bytes())==inv['sha256'],'inventory')
 need(len(data)==len({x['id'] for x in data})==len(d)and {x['id'] for x in data}==d.keys(),'unit')
 need(C(x['kind']for x in data)=={'Lean':inv['lean'],'Z3':inv['z3_records']}and len({x['bucket'] for x in data if x['kind']=='Z3'})==inv['families'],'count')
 orig=C();credit=C()
 for x in data:
  i=x['id'];need(all(x[k]==v for k,v in d[i].items()),'mismatch')
  codes=x['codes'].split();orig.update(codes);credit.update(x['credit']);need(x['credit']==sorted(set(x['credit'])) and set(x['credit'])<=set(codes),'credit')
  need(x['route']==dispatch(i)and x['review']==judge.get(i)and x['alias']==alias.get(i),'route')
  need(not x['packets'].keys()&x['detail'].keys()and x['packets'].keys()|x['detail'].keys()==set(codes),'coverage')
  need(all('unread'!=v and not v.endswith(': -') for v in x['detail'].values()),'unknown reason')
  for c in codes:
   src=claims.get(c,{}).get(i);need(x['packets'].get(c)==src,'source')
   if not src:need(x['detail'][c]==reason(c,i),'reason')
   need((c in x['credit'])==((c,src)in [('L018','1'),('L014','2')] or (c=='L010'and i in A)),'default deny')
 need({k:[n,credit[k]]for k,n in orig.items()}==D['defects'],'independent defect totals')
 need(C(x['route']for x in data)=={'plain':9621,'withheld':269,'bench':239,'merged':61,'test':154,'J8':5,'no admission':118},'distribution')
 return credit

def show(m):return ', '.join(k+'×'+str(n) for k,n in sorted(m.items())if n)or '—'
def table(data):
 yield 'Kind | Historical family | N | Dispatch | Original defects | Credited | Suggestions only | Admission scope'
 yield '---|---|---:|---|---|---|---|---'
 buckets=collections.defaultdict(list)
 for x in data:buckets[x['kind'],x['bucket']].append(x)
 for (k,b),rows in sorted(buckets.items()):
  routes=C(x['route']for x in rows);codes=C(c for x in rows for c in x['codes'].split());credit=C(c for x in rows for c in x['credit']);pro=C(c for x in rows for c in x['packets']if c not in x['credit']);pro['L010']=sum(x['id'] in M for x in rows)
  st=('complete' if routes['J8']==len(rows)else 'partial') if routes['J8']else 'benchmark only' if routes['bench'] else 'tests only' if b.startswith('tests ') else 'no pass'
  yield ' | '.join((k,'`'+b+'`',str(len(rows)),show(routes),show(codes),show(credit),show(pro),st))

def main():
 data=list(cross());credit=validate(data);print('credit',credit)
 files={'ledger26.gz':gzip.compress(b''.join((json.dumps(x,sort_keys=True)+'\n').encode()for x in data),mtime=0),'matrix26.md':('\n'.join(table(data))+'\n').encode()}
 for f,out in files.items():
  p=Path(f)
  if sys.argv[1:]==['emit']:
   need(not p.exists(),'clobber');tmp=p.with_suffix('.new');tmp.write_bytes(out);tmp.rename(p)
  else:need(out==p.read_bytes(),'drift')
  print(f,H(out))
 print('routes',C(x['route']for x in data));print('buckets',len(files['matrix26.md'].splitlines())-2)
if __name__=='__main__':main()
