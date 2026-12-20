import pyarrow.parquet as pq,pyarrow as pa,json,sys
from pathlib import Path
pa.set_cpu_count(1);pa.set_io_thread_count(1)
def cases(root='run1'):
 for d in sorted(Path(root).glob('*/done.json')):
  m=json.loads(d.read_text())
  if m.get("release")!="p2" or d.parent.name.endswith('pending') or not m['counts'].get('candidate'):continue
  src={};flags=[]
  for b in pq.ParquetFile(d.parent/'rules.parquet').iter_batches(use_threads=False):
   for r in b.to_pylist():
    a=r['act']
    if r['kind']=='rule':src[a,r['op']]=json.loads(r['payload'])
    elif r['status']=='candidate':flags.append((a,json.loads(r['payload'])))
  for a,q in flags:
   yield m,a,q,[src[a,k]['text'][i:j][:160] for k,role,i,j in q['links']]
if __name__=='__main__':
 from collections import Counter
 print(Counter((m['cc'],q['kind'],q['op']) for m,a,q,t in cases()))
