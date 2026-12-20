from pathlib import Path as P
import pyarrow as a,pyarrow.parquet as pq,json,re,hashlib
r=P('proofs/register');v=r/'extra-reading.json';s=json.loads(v.read_bytes());assert len(s)==68
for k,n in [('candidates',49),('composelean',19)]:
 path=r/(k+'.parquet');rows=pq.read_table(path,use_threads=False).to_pylist();assert len(rows)==n
 for row in rows:
  id=row['id'].split(':')[-1];key='Q'+id if row.get('kind')=='SMT' else id;phrase=s.pop(key)
  if key.startswith('Q'):
   yes=any(u in phrase for u in ('first is satisfiable','difference satisfiable: yes'));no=any(u in phrase for u in ('first is unsatisfiable','difference satisfiable: no'))
   assert yes!=no and yes==json.loads(row['attacks'])['anchor']['result'],key
   err='Answer agrees. Only the printed numbers, not the applicability or currency of the provision.'
  elif k=='candidates':
   err={'gapEdge':'Band may be empty by one; result about interval miss, not legal coverage.','commonEdge':'No erratum.','fastPair':'No erratum.','february':'No erratum.','repeat400':'Formal ordinal only; no claim about invalid dates or historical calendars.'}[key]
  else:
   row.setdefault('prior_reader',row['reader']);err='Some definitions withheld from the reading packet, not the Lean module. '+row['actual'] if 'missing' in phrase else 'No erratum.'
  row.update(reader=phrase,blind=True,reader_file_sha=hashlib.sha256(v.read_bytes()).hexdigest(),reader_comment=err)
 tmp=path.with_suffix('.new');pq.write_table(a.Table.from_pylist(rows),tmp,compression='zstd');tmp.replace(path);print(k,n,'read')
assert not s
