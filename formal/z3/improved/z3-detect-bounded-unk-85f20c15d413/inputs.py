"""Verify current official decisions; no private reducer calls."""
import sys,re,gzip,json,subprocess,hashlib
from pathlib import Path as P
import pyarrow as pa, pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
assert __debug__
root=P('../../..'); ids=P('ids').read_text().splitlines();H=lambda b:hashlib.sha256(b).hexdigest()
assert H(P('ids').read_bytes())=='85f20c15d413723c9da07b1f0f9902d38928a731b9932bbc27fa03bb7147696a'
def wire(o):return json.dumps(o,sort_keys=True,separators=(',',':')).encode()
def table(n):
 rows=pq.read_table(root/'register'/(n+'.parquet'),filters=[('id','in',ids)],use_threads=False).to_pylist()
 d={a['id']:a for a in rows};assert len(rows)==len(ids) and set(d)==set(ids);return d

def official():
 live=subprocess.check_output([sys.executable,'-B',root/'standard/lookup.py'],input=P('ids').read_bytes())
 audit=table('audit');tiers=table('tiers');frozen=map(json.loads,gzip.open('sources.jsonl.gz'))
 def read(name):
  return {v["id"]:v for v in map(json.loads,gzip.open(root/"repair"/(name+".gz"))) if v["id"] in ids}
 route,direct=read("route4"),read("direct6")
 for i,(q,a),row in zip(ids,frozen,live.splitlines(),strict=True):
  assert q==json.loads(row) and q['id']==i and a==audit[i]
  assert H(wire([H(wire([a,tiers[i]])),route[i],direct.get(i)]))==q['evidence'] and not q['digits_only']
  assert q['verified']==['L012','unique'] and q['version']=='v3' and q['q']==0 and not q['excellent']
  assert q['remaining']==a['codes'].split()==['L004','L008','L014'] and q['strength']=='unverified'
  assert q['family']==a['family']=='detect:bounded' and q['failed'] and not any(q['points'].values())
  yield q,a

def fixtures():
 # Index as register/method.py, then require complete syntax and matching preceding #eval.
 examples={}
 for tag in ['Check_dev','Check_test']:
  path=root/'../detect/bench'/(tag+'.lean');b=path.read_bytes();h=H(b)
  assert b.splitlines()[3].decode()=='  | 2, a, b => decide (a < 1 ∨ b < a)'
  for j,m in enumerate(re.finditer(rb'example : check (\d) (\d+) (\d+) = (true|false)',b)):
   i='detect:'+tag+':'+str(j)
   if i not in ids:continue
   x,y=map(int,m.group(2,3));sign=m[4]==b'true'
   assert m[1]==b'2' and b[:m.start()].endswith(f'#eval check 2 {x} {y}\n'.encode())
   assert b[m.end():].startswith(b' := by decide\n')
   def span(n):return dict(start=m.start(n),end=m.end(n),token=m[n].decode(),sha256=H(m[n]))
   examples[i]=(x,y,sign,dict(path=str(path),sha256=h,kind='generated fixture only',example=span(0),operation=span(1),x=span(2),y=span(3),expected=span(4)))
 assert set(examples)==set(ids);return examples
