"""Build a released opt-in cases wave; one process at a time, never read labels."""
from . import batch
from .release import sha
from .check import check
import json,sys,os,tempfile
import pyarrow as pa,pyarrow.parquet as pq

PANELS='practice-A practice-B final-A final-B'.split()

def verify(key):
    _,wave,panel=key.split('-',2)
    path=batch.CASES/'v11'/wave/(panel+'.parquet')
    info=check(key);c=info['counts']
    assert not info['failures'] and info['input_sha']==sha(path)
    assert pq.ParquetFile(path).metadata.num_rows==c['inputs'] and c['sides']==c['read']==c['verified']
    return info


def build(n):
    """CLI/standalone function. Uses batch module paths temporarily; not thread-safe."""
    dst=batch.TABLES;src=batch.CASES;wave=f'w{int(n):02}'
    assert str(int(n)) in json.loads((src.parents[1]/'READY-cases.json').read_bytes())['rolling_v11']
    for panel in PANELS:
        key=f'v11-{wave}-{panel}';out=dst/(key+'.parquet')
        if out.exists():verify(key);continue
        with tempfile.TemporaryDirectory(dir=dst) as tmp:
            try:
                batch.TABLES=type(dst)(tmp);batch.CASES=src/'v11'/wave
                m=batch.build(panel);assert not m['failures']
                f=batch.TABLES/(panel+'.parquet');q=batch.TABLES/out.name
                with pq.ParquetWriter(q,batch.SCHEMA,compression='zstd') as w:
                    for b in pq.ParquetFile(f).iter_batches(batch_size=4096,use_threads=False):
                        assert set(b.column('subset').to_pylist())=={panel}
                        w.write_batch(b.set_column(0,'subset',pa.array([key]*len(b))))
                assert pq.ParquetFile(q).metadata.num_rows==m['counts']['facts']
                m['subset']=key;meta=q.with_suffix('.json');meta.write_text(json.dumps(m,indent=1,sort_keys=True)+'\n')
                os.replace(meta,out.with_suffix('.json'));os.replace(q,out)
            finally:batch.TABLES=dst;batch.CASES=src
        verify(key)

if __name__=='__main__':
    for n in sys.argv[1:]:build(n)
