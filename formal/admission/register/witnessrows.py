from pathlib import Path as P
import json,hashlib,re,pyarrow as pa,pyarrow.parquet as pq
r=P('proofs/register'); H=lambda x:hashlib.sha256(x.read_bytes()).hexdigest(); L=lambda f:json.loads((r/(f+'.json')).read_text());ws=L('ws'); w=ws['base']; assert H(r/'WSbase.lean')==w['sha'] and w['rc']==0 and ws['probes']==69
text=(r/'WSbase.lean').read_text();reader=L('reader14');assert set(reader)=={'closed0','Formula.run_ok','witness_iff'}
rows=[]
for n,claim,limits in [('closed0','Reject this one compiled schedule for any inputs.','7 day branches: at most 53 against at least 60 and nonnegative action date. Ignores identity. No rule requiring the nonnegative date established from text.'),('Formula.run_ok','The software and the written rules for a formula give the same yes or no.','Arithmetic and bit indexing are shared; completion must match. This is not a second interpretation.'),('witness_iff','Yes exactly for compiled guards satisfied when missing facts are false.','The two readings agree for the same inputs. A missing exception set to false can produce a yes that disappears if it applies.')]:
 st=text.split('theorem '+n+' ',1)[1].split(':=',1)[0].strip();
 if n=='closed0':st='def g0 : Guard := '+text.split('def g0 : Guard := ',1)[1].split('\n')[0]+'\n'+st
 assert any('.'+n+"' depends" in x and 'sorryAx'not in x for x in w['ax']);rows.append(dict(kind='Lean',id=n,statement=st,reader=reader[n],claim=claim,actual=limits,grade='hold',codes='L008 L014'if n=='closed0'else 'L014',repair='Keep only as a conditional check. Audit input meaning and actual application separately.',evidence=json.dumps({'sha':w['sha'],'run':'WSbase.lean','tests':['ws.json','fmattack.json'],'source':'compose/Witness.leanpart '+ws['witness'] if n!='closed0' else 'compose/fmcert/Batch.lean via FMA.lean '+ws['fma']})))
pq.write_table(pa.Table.from_pylist(rows),r/'witnessrows.parquet'); print('rows',len(rows),H(r/'witnessrows.parquet'));print(L('fmattack').keys())
