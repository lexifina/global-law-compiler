"""Read only official current Q rows, one ID per argument or line. Never accepts scores."""
import io,sys,json,hashlib
from pathlib import Path
import pyarrow as pa,pyarrow.parquet as pq
import pyarrow.compute as pc
pa.set_cpu_count(1);pa.set_io_thread_count(1)
ids=list(dict.fromkeys(sys.argv[1:] or [s.rstrip('\n')for s in sys.stdin]))
if not ids or not all(ids):raise SystemExit('pass exact IDs as arguments or one per line on stdin')
root=Path(__file__).resolve().parent
note=json.loads((root/'snapshot.json').read_bytes());b=(root.parent/'quality.parquet').read_bytes()
if note['quality_sha256']!=hashlib.sha256(b).hexdigest():raise SystemExit('snapshot mismatch; retry after sync')
t=pq.read_table(pa.BufferReader(b),use_threads=False)
d={x['id']:x for x in t.filter(pc.is_in(t['id'],value_set=pa.array(ids))).to_pylist()}
if len(d)!=len(ids):raise SystemExit('not scored; no independent admission: '+str([i for i in ids if i not in d][:3]))
for i in ids:
    if d[i]['version']!=note['standard']:raise SystemExit('version mismatch')
    print(json.dumps(d[i],ensure_ascii=False))
