from observe14 import Path,seal,one,json,re,C,theorem,digest,H,program,project,direct
from copy import deepcopy
if not __debug__:raise RuntimeError('assertions required')
def verify(obs,inputs,key):
 assert set(obs)=={'cases','direct','solver','lean','axioms','program','observer','input','z3','freeze'}
 ids=[r['id'] for r in inputs];assert ids==sorted(obs['cases'])==[e['id'] for e in key] and len(ids)==1562
 assert obs['input']==seal('blind14.jsonl') and obs['freeze']==seal('freeze14.sha') and obs['observer']==seal('observe14.py')
 stats=C.defaultdict(C.Counter);by=C.defaultdict(dict);calls=C.defaultdict(set);loss=C.Counter();tot=0;terms=set();ops=set()
 for row,e in zip(inputs,key):
  i=row['id'];v=obs['cases'][i];r,a=project(row['text']);assert v['reading']==r and v['calls']=={k:program(k,t)for k,t in a.items()}
  assert set(v['signs'])==set(a)==set(e['expect']);f=e['row'];m=e['edit'];assert m not in by[f];by[f][m]=v['signs']
  for k,x in v['signs'].items():
   t=v['calls'][k];terms.add(t);assert type(x)==bool and obs['lean'][t] is x
   if k.startswith('Z'):
    assert obs['solver'][t] is x and obs['direct'][t] is x and direct(*a[k]) is x;ops.add(t)
   if x is not e['expect'][k]:loss[(k,m,x)]+=1
   s=stats[k];s['calls']+=1;s['yes'if x else 'no']+=1;calls[k].add(t);tot+=1
 assert terms==set(obs['lean']) and ops==set(obs['direct'])==set(obs['solver'])
 assert not loss,loss
 for variants in by.values():
  clean=variants['clean'];assert clean==variants['pad']
  for k,x in clean.items():
   s=stats[k];s['fragments']+=1;s['stable']+=1;s['distinct']=len(calls[k]);s['changed']+=int(any(k in z and z[k]!=x for z in variants.values()))
 assert len(by)==270 and all(s['changed']>=20 and s['stable']>=20 and min(s['yes'],s['no'])>0 for s in stats.values()),[(k,s)for k,s in stats.items() if s['changed']<20]
 return dict(stats=stats,calls=tot,typed=len(terms),detect=len(ops),fragments=len(by),examples=len(ids),text_values=len(set(r['text']for r in inputs)),mismatches=0)
def route(stats):
 import pyarrow.parquet as pq
 T=pq.read_table('src/proofs/repair/base.parquet',columns=['kind','family','codes','id','statement'],use_threads=False).to_pylist()
 tags=[s.split()[1:3]for s in Path('src/formal/types.tsv').read_text().splitlines() if s.split()[2]not in ('reader','record')];assert len(tags)==51
 control=Path('src/formal/Control.lean').read_text().splitlines()
 order=[l.split()[1] for l in control if l.startswith('theorem q_')];assert len(order)==102
 routes=[]
 for v in T:
  if v['kind'] not in ('Lean','Z3'):continue
  if 'L003'in v['codes']:
   j=order.index(v['id'].split(':')[1]);assert v['statement'].endswith((' false',' true')[j%2]);tag,op=tags[j//2];n=v['statement'].split('(')[1].split()[0]
   ks=[k for k in stats if not k.startswith('Z') and theorem(k)==n];code='L003'
  elif 'L004'in v['codes']:
   n=v['family'].split(':')[1];ks=[k for k in stats if k.startswith('Z'+n)];code='L004';tag=op=n
  else:continue
  assert ks;routes.append(dict(id=v['id'],code=code,profile=tag,old_op=op,kernel=n,replacement=sorted(ks),claim='retire example; test shared predicate only; no transfer or admission'))
 assert len(routes)==len(set(r['id']for r in routes))==371
 return routes
def load():
 assert seal('observed14.sha')=='88a5f199198f4c539f714d014bde3d7000efc2259f1fda6f5c059f3655ff119a'
 for l in Path('observed14.sha').read_text().splitlines():
  h,p=l.split();assert h==seal(p)
 return json.loads(Path('observed14.json').read_text()),list(map(json.loads,one('blind14.jsonl').splitlines())),list(map(json.loads,one('key14.jsonl').splitlines()))
if __name__=='__main__':
 obs,inputs,key=load();s=verify(obs,inputs,key);r=route(s['stats']);print({k:v for k,v in s.items()if k!='stats'},len(r));print({k:x['changed']for k,x in s['stats'].items()})
 for f,obj in [('routes14.json',r),('score14.json',s)]:
  p=Path(f);text=json.dumps(obj,sort_keys=True,indent=1)+'\n'
  if p.exists():assert p.read_text()==text
  else:
   with p.open('x')as h:h.write(text)
