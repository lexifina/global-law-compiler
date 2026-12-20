"""Split one inventory by act; concatenate results for the existing batch API."""
import sys,os,json,hashlib
from collections import Counter
import pyarrow as pa,pyarrow.parquet as pq
from .batch import TABLES,SCHEMA,version
from .check import check

SOURCE=TABLES/'inventory-extra-unseen.parquet'
KEYS='extra-u0 extra-u1 extra-u2 extra-u3'.split()

def split():
    src=pq.ParquetFile(SOURCE)
    writers=[pq.ParquetWriter(TABLES/f'inventory-{name}.parquet',src.schema_arrow,compression='zstd') for name in KEYS]
    rows=Counter()
    for b in src.iter_batches(batch_size=4096,use_threads=False):
        labels=[hashlib.sha256(x.encode()).digest()[0]%len(KEYS) for x in b.column('act_id').to_pylist()]
        for i,w in enumerate(writers):
            y=b.filter(pa.array([v==i for v in labels]))
            if len(y):w.write_batch(y);rows[i]+=len(y)
    for w in writers:w.close()
    assert sum(rows.values())==src.metadata.num_rows
    print('split',rows)


def join():
    tmp=TABLES/'extra-unseen.partial';out=tmp.with_suffix('.parquet');h=hashlib.file_digest(SOURCE.open('rb'),'sha256').hexdigest()
    result=dict(subset='extra-unseen',engine=version(),input_sha=h,seconds=0,acts_read=0)
    with pq.ParquetWriter(tmp,SCHEMA,compression='zstd',compression_level=4) as w:
        for name in KEYS:
            m=check(name)
            assert m['input_sha']==hashlib.file_digest((TABLES/f'inventory-{name}.parquet').open('rb'),'sha256').hexdigest()
            for k,v in m.items():
                if isinstance(v,dict):result.setdefault(k,Counter()).update(v)
                if k in ('seconds','acts_read'):result[k]+=v
            for batch in pq.ParquetFile(TABLES/f'{name}.parquet').iter_batches(16384,use_threads=False):w.write_batch(batch)
    assert pq.ParquetFile(tmp).metadata.num_rows==result['counts']['facts']
    assert pq.ParquetFile(SOURCE).metadata.num_rows==result['counts']['inputs']
    os.replace(tmp,out);out.with_suffix('.json').write_text(json.dumps(result,indent=1,sort_keys=True)+'\n');print('joined',result['counts'],result['failures'])

if __name__=='__main__':{'split':split,'join':join}[sys.argv[1]]()
