'''Read through physical ordinals, no access to the producer's reader.'''
from pathlib import Path as P
import pyarrow.parquet as pq,json,gzip,hashlib
H=lambda x:hashlib.sha256(x).hexdigest()
r=P('proofs/standard');data=list(map(json.loads,gzip.open(r/'inputs.gz')));assert len(data)==105
out={}
for cc in ['jp','nl','pl']:
 f=P('/data/lint/index')/cc/'provisions.parquet'
 h=H(f.read_bytes());wanted={d['ordinal']:d for d in data if d['source']['cc']==cc};assert {d['file_sha']for d in wanted.values()}=={h}
 b=0
 for batch in pq.ParquetFile(f).iter_batches(columns=['text','prov_id','act_id'],use_threads=False):
  for i in sorted(wanted):
   if i>=b+batch.num_rows:break
   assert i>=b;d=wanted.pop(i);s=d['source'];a=batch.slice(i-b,1).to_pylist()[0];t=a['text']
   assert t==d['text']and a['prov_id']==s['provision']and a['act_id']==s['act']and H(t.encode())==s['sha256']and s['collection']=='index/'+cc
   out[cc+'/'+str(i)]=a
  b+=batch.num_rows
  if not wanted:break
 assert not wanted;print(cc,h,b)
assert len(out)==105
(P('proofs/register')/'rawS.json').write_text(json.dumps(out,sort_keys=True,ensure_ascii=False)+'\n')
