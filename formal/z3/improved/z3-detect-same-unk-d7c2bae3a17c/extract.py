import json,pyarrow as pa,pyarrow.parquet as pq,collections as c,hashlib,gzip
pa.set_cpu_count(1);pa.set_io_thread_count(1)
ids=open('ids').read().splitlines(); r=[]
for f in ['quality','register/audit']:
 t=pq.read_table('../../../'+f+'.parquet',filters=[('id','in',ids)],use_threads=False).to_pylist(); assert len(t)==len(ids); r.append({v['id']:v for v in t})
with gzip.open('sources.jsonl.gz','xt') as out:
 for i in ids:
  q,a=[d[i] for d in r];print(json.dumps([q,a],separators=(',',':')),file=out)
es=[json.loads(a['evidence']) for a in r[1].values()];print(c.Counter(i.split(':')[1] for i in ids));print(c.Counter((type(e['x']).__name__,type(e['y']).__name__,e['answer'],e['erased'],str(e['drops'])) for e in es)); ps=c.Counter((e['x'],e['y']) for e in es);print(len(ps),ps.most_common(10));print(min(ps),max(ps));print(list(r[1].values())[-1]['composition'][:900]); print(c.Counter(a['statement'] for a in r[1].values()).most_common(4));print(c.Counter(tuple(v['verified']) for v in r[0].values()));
