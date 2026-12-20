'''Read-only check for 00:51 quality v3 vs the census + independent receipts. Run in work, ../venv/bin/python -B'''
from pathlib import Path as P
import hashlib,sys,json,collections as C
import pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
p=P('proofs'); r=p/'register';sys.path.insert(0,'proofs/standard')
from q3 import sealed3
sha=lambda path:hashlib.sha256(P(path).read_bytes()).hexdigest()
assert __debug__ and sha(p/'gate/trusted.sha')=='21665c0fa751d1da1d776eedfe715b7bd97ca1b75dd336768ff598b80bea1eeb'
def get(f):return pq.read_table(f,use_threads=False).to_pylist()
q=p/'quality.parquet';print('quality',sha(q));assert sha(q)=='d21212ec8bc7ba5b617684a1b6e8804f7d7f741eed56f3b71610094b9d1df3e2'
def one(rows):
 t={x['id']:x for x in rows};assert len(t)==len(rows);return t
base=one([x for name in ('audit','roll50')for x in get(r/(name+'.parquet')) if x['kind']!='family'])
adm=one([x for group in '8SVF' for x in get(r/f'admissions{group}.parquet')]);assert len(base)==11160 and len(adm)==38 and len(set(base)&set(adm))==8
allq=one(get(q));assert set(allq)==set(base)|set(adm)
counts=C.Counter()
for i,x in allq.items():
 y=adm.get(i) or base[i]; assert x['kind']==y['kind'].lower() and x['version']=='v3'
 if i in adm:
  assert all(sha(y[a])==y[b] for a,b in [('receipt','receipt_sha'),('claimcard','claim_sha')]); assert 'proofs/register/'+x['receipt']==y['receipt']
  d=json.loads(P(y['receipt']).read_bytes());v=sealed3('lean',d['quality']); assert all(v[a]==x[a] for a in ('q','v1_q','excellent','failed','v2_q','review_sha')),(i,v,x)
  assert x['excellent']==(y['grade']=='excellent')==(d['result']=='PASS'); assert y['q']==x['v1_q']
 else:assert not x['receipt'] and x['failed'] and x['q']==0 and not x['excellent']
 assert x['excellent']==(not x['failed'] and x['q']>=80)
 counts[x['kind'], i in adm, x['excellent'], x['q']]+=1
print('Exact ID union',len(allq),counts)
assert sha(q)=='d21212ec8bc7ba5b617684a1b6e8804f7d7f741eed56f3b71610094b9d1df3e2'
