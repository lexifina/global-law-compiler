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
assert H(Path('ids').read_bytes())=='3e55458e48f8a5eafedfae26300597e869c60e2636ac845fbf84451dbf5ab617'
ids=Path('ids').read_text().splitlines()
def select(lst):
 a=[r for r in lst if r['id'] in ids];b={r['id']:r for r in a};assert len(a)==len(b)==len(ids)==55;return b
rows=select(pq.read_table(R/'register/audit.parquet',filters=[('id','in',ids)],use_threads=False).to_pylist())
