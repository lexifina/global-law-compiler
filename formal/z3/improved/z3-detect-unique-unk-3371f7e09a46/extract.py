import json,pyarrow as pa,pyarrow.parquet as pq,collections as c,hashlib,gzip
pa.set_cpu_count(1);pa.set_io_thread_count(1)
ids=open('ids').read().splitlines(); r=[]
for f in ['quality','register/audit']:
 t=pq.read_table('../../../'+f+'.parquet',filters=[('id','in',ids)],use_threads=False).to_pylist(); assert len(t)==len(ids); r.append({v['id']:v for v in t})
with gzip.open('sources.jsonl.gz','xt') as out:
 for i in ids:
  q,a=[d[i] for d in r];print(json.dumps([q,a],separators=(',',':')),file=out)
