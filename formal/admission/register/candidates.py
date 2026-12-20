"""Index v3 acceptance receipts separately; necessary conditions, not a promotion to finding."""
from pathlib import Path as P
from collections import Counter
import json,gzip,hashlib,pyarrow as pa,pyarrow.parquet as pq
G=P('proofs/gate');R=P('proofs/register');h=lambda b:hashlib.sha256(b).hexdigest();J=lambda m:json.dumps(m,ensure_ascii=False,sort_keys=True)
rows=[];tot=Counter();used=set()
for kind,ext,n in [('lean','lean',5),('smt','smt2',44)]:
 path=G/f'v3-{kind}.audit.gz';receipt=h(path.read_bytes());lines=list(gzip.open(path));assert len(lines)==n
 for j,(raw,f)in enumerate(zip(lines,sorted((G/'cards').glob('*.'+ext)),strict=True),1):
  a=json.loads(raw);assert a['result']=='PASS';m=json.load(f.with_suffix('.json').open());e=a['evidence'];i=m['witness']['id'];k=m['failure']['id']
  assert m['statement']==h(f.read_bytes()) and m['statement']not in used;used.add(m['statement']);assert a['seconds']<115
  if kind=='lean':
   assert set(e['links'])=={str(i),str(k)} and m['id']==f.stem and e['real_checks']==42
   assert all(len(r)==21 for r in e['links'].values());u=e['countermodels'];at=e['expected_failures'];assert all('remove:'+v in at for v in u)
   tot['countermodels']+=len(u);tot['kernel_ground']+=42
   for x in at:tot[x.split(':')[0]]+=1
   evidence=dict(axioms=e['axioms'],failures=at,deletions=u,witness=e['links'][str(i)][0],twin=e['links'][str(k)][0])
   actual='Conditional theorem about numbers. Both real controls and forty edits evaluate. Failure case is for the operation or a weakened assertion, never a counterexample to a proved theorem.'
  else:
   assert e['id']==i;steps=e['steps'];assert len(steps)==22 and steps[0]['i']==i and steps[-1]['i']==k and steps[0]['result']!=steps[-1]['result']
   orig=steps[0];assert [s['edit'] for s in steps]==[*range(21),0]
   for s in steps:
    assert s['background']['result']==s['example']['result']=='sat' and s['opposite']['result']=='unsat' and len(s['opposite']['core'])>=2
    assert s['second']==(['sat','sat','unsat']if s['result']else ['sat','unsat','sat']);tot['solver_records']+=1
    if s['i']==i and s['edit']>0:tot['flip' if s['result']!=orig['result']else 'same']+=1
   redundant=[name for name,r in orig['drop'].items()if r['result']=='unsat'];evidence=dict(anchor=orig,twin=steps[-1],dispensable_for_this_polarity=redundant)
   tot['fields']+=len(orig['drop']);tot['redundant_fields']+=len(redundant);tot['with_redundancy']+=int(bool(redundant))
   actual='Pinned arithmetic on two readings of the same bytes. Any listed fields may be dropped individually for this answer. No inference about applicability.'
  rows.append(dict(id=str(m['id']),kind=m['kind'],statement=f.read_text(),statement_sha=m['statement'],card=J(m),claim=m['sentence'],scope=m['scope'],actual=actual,fix='Review scope and attach evidence of live use before claiming discovery or coverage.',grade='candidate only; PASS v3 restricted tests',anchors=J([m['witness'],m['failure']]),use=J(m['uses']),attacks=J(evidence),receipt_file=str(path),receipt_sha=receipt,line=j,line_sha=h(raw),elapsed=a['seconds']))
assert len(rows)==len(used)==49
pq.write_table(pa.Table.from_pylist(rows),R/'candidates.parquet',compression='zstd');print(tot);(R/'candidates.json').write_text(J(tot))
