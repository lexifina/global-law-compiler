import os,sys,json,gzip,hashlib,subprocess,collections
from pathlib import Path
import pyarrow as pa, pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
home=Path(__file__).resolve().parent; R=home.parents[2]; rep=R/'repair'; tools=home.parent/'tools'
sys.path[:0]=[str(rep),str(tools)]
os.chdir(rep)
import direct6 as dr, explain37 as ex
os.chdir(home)
H=lambda b:hashlib.sha256(b).hexdigest()
assert H(Path('ids').read_bytes())=='716b5a1b6d7d2eb8f2d5608bf89385f23cfc172bbfa9e0699f171650951e3ecc'
ids=Path('ids').read_text().splitlines()
def select(lst):
 a=[r for r in lst if r['id'] in ids];b={r['id']:r for r in a};assert len(a)==len(b)==len(ids)==130;return b
rows=select(pq.read_table(R/'register/audit.parquet',filters=[('id','in',ids)],use_threads=False).to_pylist())
