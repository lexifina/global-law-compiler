'''Run from work only after independent audit and gate CLI, before notifying submitter.'''
import json,hashlib,pyarrow as pa,pyarrow.parquet as pq
from pathlib import Path as P
b=P('proofs/register');d=b/'resultsS';p=P('proofs/gate/span');h=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();m=b/'sealS.sha';assert h(m)=='9e0a47d349241dd1ea7fda0a00662b77aeac1e70a7e5d9c2c792982dbcd9c474'
rows=[];files=[m,b/'alignS.md']
for n in range(1,11):
 k='%02d'%n;f=d/(k+'.log');g=p/(k+'.json');t=json.loads(g.read_bytes());x=json.loads(f.read_bytes());i=x['id'];assert x['manifest']==t['manifest']==h(m)and x['claim']==h(g) and i==t['id'] and t['key']==k
 w=x['evidence'];q=x['quality'];assert q['excellent']and x['result']=='PASS'and not x['codes'] and q['q']==100 and not q['failed']and w['applied']==105
 a=d/(k+'.fail');y=json.loads(a.read_bytes());assert y['result']=='FAIL'and 'PROFILE-MISMATCH'in y['codes'] and not y['quality']['excellent']
 rows.append(dict(id=i,kind='Lean',family='general',statement=t['statement'],reader=t['blind'],claim=t['plain'],actual=t['plain']+' Typed annotations given, no reading.',grade='excellent',q=q['q'],codes='',repair='Use only on the specified typed streams, no legal inference.',receipt=str(f),claimcard=str(g),receipt_sha=h(f),claim_sha=h(g),applications=w['applied'],seconds=w['seconds'],evidence=f.read_text().strip()));files.extend([g,f,a]);print(k,w['applied'],w['seconds'])
assert len({r['id']for r in rows})==10
f=b/'admissionsS.parquet';pq.write_table(pa.Table.from_pylist(rows),str(f)+'.new');P(str(f)+'.new').replace(f);files.append(f);(b/'admissionsS.sha').write_text(''.join(h(g)+'  '+str(g)+'\n' for g in files));print(len(rows),'excellent',h(f),h(b/'admissionsS.sha'))
