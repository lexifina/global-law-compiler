"""read-only input verification. No legal text."""
from pathlib import Path as P
import pyarrow as pa,pyarrow.parquet as pq
import json,hashlib,sys
pa.set_cpu_count(1);pa.set_io_thread_count(1)
assert __debug__
H=lambda b:hashlib.sha256(b).hexdigest()
J=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'))
ids=P('ids').read_text().splitlines();assert len(ids)==len(set(ids))==85 and H(P('ids').read_bytes())[:12]=='8df8385a49c9'
root=P('../../..'); files={}
def read(p):
 b=(root/p).read_bytes();files[p]=H(b);return b
def pqrows(f):
 t=pq.read_table(pa.BufferReader(read('register/'+f+'.parquet')),filters=[('id','in',ids)],use_threads=False)
 assert t.num_rows==len(ids);return {r['id']:r for r in t.to_pylist()}
a,t=pqrows('audit'),pqrows('tiers')
b=read('register/curves.jsonl');assert b==read('../formal/curves.jsonl'); read('register/build.py');read('STANDARD.md');read('standard/lookup.py');read('../formal/bench.py')
assert files['register/audit.parquet']=='366c25f91bb490fd7a4708a920ddcd52c443080a935e29ba0527bfa805e1b541'
assert files['../formal/bench.py']=='9cc77f4420eae4d7fc8b508bcabe86274690944df1136c206878a7a939436c10'
lines=b.splitlines(keepends=True); rows=[];needs={}
for i,q in zip(ids,map(json.loads,open('official.jsonl')),strict=True):
 assert i==q['id'] and H(J([a[i],t[i]]).encode())==q['evidence']
 assert q['strength']=='timing' and q['version']=='v3' and q['q']==0 and q['verified']==[] and not q['excellent'] and not any(q['points'].values())
 assert t[i]['group']=='timing' and a[i]['grade']=='benchmark' and 'unique' in q['failed'] and 'search' in q['failed']
 name,num=i.split(':');assert name=='curves.jsonl';k=int(num);l=lines[k];s=sum(map(len,lines[:k]));x=json.loads(l)
 assert a[i]['statement']==a[i]['evidence']==json.dumps(x,separators=(',',':')) and q['family']=='bench:'+x['task']
 assert x['method'] in ['z3','idl','exists','div'] and x['detail']=='' and (x['result'],x['rc']) in [('true',0),('false',0),('timeout',-24)]
 if x['source']!='gen':needs.setdefault(x['source'],set()).add(x['task'])
 rows.append(dict(id=i,index=k,span=[s,s+len(l)],sha256=H(l),quality=q,workload=x,audit=a[i],tiers=t[i]))
# Keep only the needed anonymous tables; no act or metadata.
z={}
for x in json.loads(read('../formal/sizes.json')):
 cc=x['cc']
 if cc not in needs:continue
 assert cc not in z;z[cc]={k:x[k] for k in ('rows','edges','numbers') if k!='numbers' or 'duplicate' in needs[cc]}
assert z.keys()==needs.keys()
print(J(dict(files=files,rows=rows,tables=z)))
