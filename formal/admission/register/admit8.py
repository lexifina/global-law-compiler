'''Per-claim supplements to r1. Rebuild only after authenticated CLI replay by auditor.'''
import json, hashlib,pyarrow as pa,pyarrow.parquet as pq
from pathlib import Path as P
b=P('proofs/register');d=b/'results8';p=P('proofs/gate/stream');h=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();a={r['id']:r for r in pq.read_table(b/'audit.parquet',use_threads=False).to_pylist()}
assert h(b/'audit.parquet')=='366c25f91bb490fd7a4708a920ddcd52c443080a935e29ba0527bfa805e1b541' and h(b/'j8.sha')=='790149691f4845f6542ba3eb1b3a4c57472b94d6d6d9414cf57b28b1b1438e41'
rows=[];files=[b/'j8.sha',b/'align8.md'];accepted=[]
for k in 'lists omission duplicate jump adjacent absent omitted doubled'.split():
 f=d/(k+'.log');g=p/(k+'.json');t=json.loads(g.read_bytes())
 if not f.exists()or not f.stat().st_size:continue
 x=json.loads(f.read_bytes());i=x['id'];assert x['manifest']==t['manifest']==h(b/'j8.sha')and x['claim']==h(g) and i==t['id'] and t['key']==k
 w=x['evidence'];q=x['quality'];yes=q['excellent'];r=a[i];assert r['family']=='general' and set(r['codes'].split())==set(w['historicalCodesClosed'])
 assert yes==(x['result']=='PASS')==(not x['codes'])==(k not in ('absent','omitted','doubled')) and q['q']==100*yes and (not q['failed'])==yes
 if yes:accepted.append(i)
 rows.append(dict(id=i,kind=r['kind'],family=r['family'],statement=t['statement'],reader=t['blind'],claim=t['plain'],actual=t['plain']+' No interpretation of printed values.',grade='excellent'if yes else 'deny',q=q['q'],codes=' '.join(x['codes']),repair=w['refusal'] or 'Use in proof-repair dispatch; no legal inference.',receipt=str(f),claimcard=str(g),receipt_sha=h(f),claim_sha=h(g),applications=w['applied'],positive=w['signs'].get('true',0),seconds=w['seconds'],evidence=f.read_text().strip()));files.extend([g,f]);print(k,q['q'],w['applied'],w['seconds'],x['codes'])
assert rows
f=b/'admissions8.parquet';pq.write_table(pa.Table.from_pylist(rows),str(f)+'.new');P(str(f)+'.new').replace(f);files.append(f);(b/'admissions8.sha').write_text(''.join(h(g)+'  '+str(g)+'\n' for g in files));print(len(accepted),'excellent',h(f))
