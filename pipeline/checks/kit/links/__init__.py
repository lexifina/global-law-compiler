"""Versioned held-source link retrieval; no inference of current effect."""
from pathlib import Path
from functools import lru_cache
import hashlib
import pyarrow.parquet as pq

ROOT=Path('/data/lint')
DATA=Path(__file__).parent/'data'
TABLES='life language constitution powers eu treaty families decision'.split()

def pairs(table,cc=None):
    if table not in TABLES: raise ValueError(table)
    for batch in pq.ParquetFile(DATA/(table+'.parquet')).iter_batches(1024):
        for r in batch.to_pylist():
            if not cc or any(d and d['cc']==cc.lower() for d in (r['doc'],r['second'])):
                yield r

@lru_cache(8)
def _read(path,mtime,size):
    b=path.read_bytes()
    return b,hashlib.sha256(b).hexdigest()

def read(file):
    p=(ROOT/file).resolve()
    if not p.is_relative_to(ROOT): raise ValueError(file)
    st=p.stat()
    return _read(p,st.st_mtime_ns,st.st_size)

def source(doc):
    """Replay a link endpoint. Refuse out-of-range, modified or split Unicode."""
    b,h=read(doc['file']); i,j=doc['start'],doc['end']
    if h!=doc['sha'] or not 0<=i<j<=len(b): raise ValueError('stale or invalid span')
    return b[i:j].decode()
