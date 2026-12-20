'''Check rebuilt content without writing over any snapshot. From work; pyarrow env.'''
from pathlib import Path
import pyarrow as pa,pyarrow.parquet as pq,contextlib,io,hashlib
pa.set_cpu_count(1);pa.set_io_thread_count(1)
R=Path('proofs/register'); outputs=[]
def compare(t,p,**kwargs):
 actual=pq.read_table(p,use_threads=False);assert t.column_names==actual.column_names and t.num_rows==actual.num_rows
 dif=[n for n in actual.column_names if not t[n].equals(actual[n])];print(p,t.num_rows,'changed columns',dif,hashlib.sha256(p.read_bytes()).hexdigest());assert not dif;outputs.append(p)
def check(path):
 txt=path.read_text();changes=[("pq.write_table(pa.Table.from_pylist(X),str(path)+'.new',compression='zstd');P(str(path)+'.new').replace(path)","compare(pa.Table.from_pylist(X),path)"),('pq.write_table(pa.Table.from_pylist(S),b/', 'compare(pa.Table.from_pylist(S),b/') ] if path.name=='build.py' else [("pq.write_table(t,str(p)+'.new');assert t.equals(pq.read_table(str(p)+'.new',use_threads=False));P(str(p)+'.new').replace(p)","compare(t,p)")]
 for s,v in changes:
  assert txt.count(s)==1;txt=txt.replace(s,v)
 assert 'write_table' not in txt
 exec(compile(txt,str(path),'exec'),dict(compare=compare,__name__='regen'))
check(R/'build.py');check(R/'roll50.py');assert len(outputs)==4
