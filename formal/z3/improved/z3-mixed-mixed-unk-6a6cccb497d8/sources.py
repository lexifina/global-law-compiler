"""Derived from detect-unique/inputs.py; generated fixtures only."""
import sys,re,gzip,json,subprocess,ast
from pathlib import Path as P
import pyarrow as pa, pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
sys.path.insert(0,'../tools');from share_window1 import *
root=P('../../..'); rep=root/'repair'; ids=P('ids').read_text().splitlines();work=root/'..'
sys.path.insert(0,str(rep));import route4 as R
assert __debug__ and H(P('ids').read_bytes())=='6a6cccb497d81b12b730a5443f77293704043dd8237dc3d7b617085de1695740'
def index(rows):
 d={}
 for row in rows:
  if row['id'] in ids:
   assert row['id'] not in d;d[row['id']]=row
 return d

def official():
 live=subprocess.check_output([sys.executable,'-B',root/'standard/lookup.py'],input=P('ids').read_bytes())
 def tab(n):return index(pq.read_table(root/'register'/(n+'.parquet'),filters=[('id','in',ids)],use_threads=False).to_pylist())
 audit,tier=tab('audit'),tab('tiers');frozen=map(json.loads,gzip.open('sources.jsonl.gz'))
 def read(n):return index(map(json.loads,gzip.open(rep/(n+'.gz'))))
 route=read('route4');assert not read('direct6');loc=index(json.load(open(rep/'wave5.json')))
 for i,(q,a),row in zip(ids,frozen,live.splitlines(),strict=True):
  assert q==json.loads(row) and q['id']==i and a==audit[i] and q['family']==a['family']
  assert H(wire([H(wire([a,tier[i]])),route[i],None]))==q['evidence'] and not q['digits_only']
  assert q['version']=='v3' and q['q']==0 and not q['excellent'] and q['failed'] and not any(q['points'].values())
  assert q['remaining']==a['codes'].split() and 'L014' in q['remaining']
  assert q['verified']==(['L012'] if q['family']=='w01:equal' else ['L012','unique'])
  u=dict(R.wave(a),prior_L017='L017' in a['codes'].split());assert u==route[i] and [u['query']]==q['query']
  if not i.startswith('detect:'):assert all(loc[i][k]==u[k] for k in ('args','query'))
  yield q,a,u,loc.get(i)

def examples():
 for tag in ['Check_dev','Check_test']:
  path=work/'detect/bench'/(tag+'.lean');b=path.read_bytes();h=H(b)
  assert b.splitlines()[4].decode()=='  | _, a, b => decide (a < b)'
  for j,m in enumerate(re.finditer(rb'example : check (\d) (\d+) (\d+) = (true|false)',b)):
   i='detect:'+tag+':'+str(j)
   if i not in ids:continue
   x,y=map(int,m.group(2,3));sign=m[4]==b'true'
   assert m[1]==b'3' and b[:m.start()].endswith(f'#eval check 3 {x} {y}\n'.encode())
   assert b[m.end():].startswith(b' := by decide\n') and sign==(x<y)
   def span(n):return dict(start=m.start(n),end=m.end(n),token=m[n].decode(),sha256=H(m[n]))
   yield i,([x,y],dict(path=str(path),sha256=h,example=span(0),operation=span(1),x=span(2),y=span(3),expected=span(4)))

def wave_sources():
 def tree(path):return ast.parse((work/'waves/w01'/path).read_text()).body
 def fold(x):
  if isinstance(x,ast.BinOp) and isinstance(x.op,ast.Add):return fold(x.left)+fold(x.right)
  if isinstance(x,(ast.List,ast.Tuple)):return [fold(z) for z in x.elts]
  return ast.literal_eval(x)
 r,=[fold(node.value) for node in tree('replay.py') if isinstance(node,ast.Assign) and node.targets[0].id=='rows']
 parts=ast.literal_eval(next(z.iter for z in tree('checkparts.py') if isinstance(z,ast.For)))
 return {i:dict(text=t,a=a,b=b,x=x,y=y) for i,t,a,b,x,y in r},{i:dict(parts=p,n=n) for i,p,n in parts},json.load(open(work/'waves/w06/places.json'))

def reconcile(ex,ws,i,f,u,e):
 r,s,p=ws;args=u['args'];sat=u['query']=='sat'
 if f=='future':
  x,b=ex[i];assert x==args and not sat and u['reported'];return b
 assert H((work/e['file']).read_bytes())==e['sha']
 if f=='real':
  z=p[i.split(':')[-1]];l=z['lower'];h=z['higher'];m=l['t'] in ('age','vote') or h['low']
  assert z['detail'][0]!=None and l['cc']==h['cc']
  a,b=[str(F(t['val'][0])) for t in (l,h)]
  assert args==[a,'<=' if m else '>=','>' if m else '<',b] and sat
  assert e['reader']==dict(low=a,high=b,type=l['t'],minimum=m)
  if l['t']=='vote':assert l['val'][1]==h['val'][1]=='share' and m
  return dict(key=i.split(':')[-1],units=[l['val'][1],h['val'][1]],topics=[l['t'],h['t']],direction='ascending' if m else 'descending',record=H(wire(z)))
 k,j=map(int,i.split(':')[2:]);assert sat==(j==0)
 if f=='sum':
  d=s[k];n=d['n'];assert args==[d['parts'],n if not j else {30:14,46:5}.get(k,n+1)]
 else:
  d=r[k];assert args==[d['y'] if j else d['x'],d['x']] and (k==37)==(f=='replay')
 assert d==e['reader'];return dict(key=k,index=j,reader=H(wire(d)))
