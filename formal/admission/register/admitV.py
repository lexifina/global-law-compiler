'''Run from work only after independent audit and gate CLI, before notifying submitter.'''
import json,hashlib,pyarrow as pa,pyarrow.parquet as pq
from pathlib import Path as P
b=P('proofs/register');d=b/'resultsV';p=P('proofs/gate/mask');h=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();m=b/'sealV.sha';assert h(m)=='42505bdc94d5ce1968ddac28b59feb11c2dbc507b2e78f73106a00971eda4d7c'
rows=[];files=[m,b/'alignV.md']
for n in range(1,11):
 k='%02d'%n;f=d/(k+'.log');g=p/(k+'.json');t=json.loads(g.read_bytes());x=json.loads(f.read_bytes());i=x['id'];assert x['manifest']==t['manifest']==h(m)and x['claim']==h(g) and i==t['id'] and t['key']==k
 w=x['evidence'];q=x['quality']
 if k=='08':assert not q['excellent'] and x['result']=='FAIL'and 'L005'in x['codes']and q['q']==0 and 'witness'in q['failed']
 else:assert q['excellent']and x['result']=='PASS'and not x['codes'] and q['q']==100 and not q['failed']and w['applied']==105
 a=d/(k+'.fail');y=json.loads(a.read_bytes());assert y['result']=='FAIL'and 'PROFILE-MISMATCH'in y['codes'] and not y['quality']['excellent']
 rows.append(dict(id=i,kind='Lean',family='general',statement=t['statement'],reader=t['blind'],claim=t['plain'],actual=t['plain']+' Typed annotations given, no reading.',grade='excellent' if k!='08' else 'hold',q=q['q'],codes='L005' if k=='08' else '',repair='Empty marked pieces impossible on scanner output. Limit to synthetic stress.' if k=='08' else 'Use only on the specified typed streams, no legal inference.',receipt=str(f),claimcard=str(g),receipt_sha=h(f),claim_sha=h(g),applications=w['applied'],seconds=w['seconds'],evidence=f.read_text().strip()));files.extend([g,f,a]);print(k,w['applied'],w['seconds'])
assert len({r['id']for r in rows})==10
f=b/'admissionsV.parquet';pq.write_table(pa.Table.from_pylist(rows),str(f)+'.new');P(str(f)+'.new').replace(f);files.append(f);(b/'admissionsV.sha').write_text(''.join(h(g)+'  '+str(g)+'\n' for g in files));print(len(rows),'audited, 9 excellent',h(f),h(b/'admissionsV.sha'))
