import json,hashlib
from pathlib import Path as P
import pyarrow as pa,pyarrow.parquet as pq
r=P('proofs/register');D=lambda f:json.loads((r/(f+'.json')).read_bytes());sha=lambda f:hashlib.sha256((r/f).read_bytes()).hexdigest()
b=D('extension-reading');pack=D('extpack');out=[];assert set(pack)==set(b) and len(b)==27
ship=D('ship2')['files'];cal={P(k).name:v for k,v in D('clockcheck')['hashes'].items()}
for k,x in pack.items():
 rec=dict(id='extension:'+k,stmt=x['stmt'],file=x['file'],sha=x['sha'],reader=b[k],blind=True,hashes=json.dumps({f:sha(f) for f in ['extension-reading.json','extpack.json','extpack.txt']}),admit=False)
 if k.startswith('Q'):
  voyage=x['kind'].startswith('voyage:');a=ship if voyage else cal
  assert x['sha']==a[P(x['file']).name] and all(z=='sat' for z in x['controls'].values())
  drift=[f for f,h in x['files'].items() if f in a and a[f]!=h];assert voyage or not drift;assert (not voyage or 'voyage.py' not in drift)
  s,t=x['other_solver'];assert s==x['primary']['result']==b[k].split(':')[0].lower() and t==x['inverse']['result']=='sat' and x['verdict']=='UNKNOWN';assert x['signal']==(s=='unsat')
  if s=='unsat':assert set(x['labels'])==set(x['primary']['core']) and any('SCENARIO ONLY' in w for w in x['labels'])
  file='ship2.json' if voyage else 'clockcheck.json'
  rec.update(kind='Z3',family=x['kind'],claim=x['target']+' [scenario; retained as UNKNOWN]',grade='conditional search',actual=('Possible with selected activity flags; their legal truth is open. Stress test on earlier pipeline, same voyage module.' if voyage else 'Under the modelled start, activation and weekend rules, ' + ('no weekday gives enough time.' if s=='unsat' else 'at least one weekday gives enough time.')+' The start restriction is supplied, not proved.'),codes='L014' if voyage else 'L011,L014',fix=('Ground activity and permission on one dated voyage, independently.' if voyage else 'Keep valid weekday, event and applicable rule fixed; negate just task compliance. Test advance performance separately.'),attacks=json.dumps(dict(pack=x,reference=file,reference_sha=sha(file),changes_since_stress=drift)),reader_comment='Sign agrees; printed assignment not run.' if s=='sat' else 'Agrees on projected impossibility only.')
 else:
  isP=x['file'].startswith('Priority.');f='priority' if isP else 'liacheck';a=D(f);assert x['sha']==a['part'] and a['source']==pack['Q1' if isP else 'Q6']['sha']
  assert [i for i,q in enumerate(a['tests']) if q['accepted']]==[0,len(a['tests'])-2]
  cov='Priority truth on a downward directed graph' if isP else 'One-way rejection of infeasible arithmetic branches'
  rec.update(kind='Lean',family=f,claim=cov,grade='conditional theorem',actual=('Assignment unique, not necessarily a single winner; graph input not derived here.' if isP else 'Certificate acceptance is sufficient, not necessary. No coverage guarantee for dropped flags or parity.')+' Supports this fragment only; synchronized sign change survives.',codes='L014 risk at interface',fix='Pin external truth convention; validate generated inputs and link running code.',attacks=json.dumps(dict(probe=f+'.json',sha=sha(f+'.json'),test_scope='module, not individually isolated',base=a['lean'],source=a['source'])),reader_comment='unfoldRows body omitted from reader input; present in source' if k=='unfold_ok' else 'No material discrepancy.')
 out.append(rec)
assert len(out)==27
p=r/'extension.new';pq.write_table(pa.Table.from_pylist(out),p,compression='zstd');p.replace(r/'extension.parquet')
e=dict(lean=12,z3=15,held_input_files=2,primary_sat=9,primary_unsat=6,signals=6,legal_unknown=15,blind_sign_agree=15,second_solver_agree_both=15,legal_admitted=0,meaning='Follow-up only, outside the frozen count. Six impossible schedules rely on a supplied ban on acting before notice. All ten negative examples in the calendar stress run could deactivate the case or leave the weekday domain. All twelve Lean results survive coordinated inversion of the shared flag convention; outside examples fail.')
(r/'extension.json').write_text(json.dumps(dict(extension=e),indent=1));print(e)
