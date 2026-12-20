from scan import *
seed=190720005
name='dp005-depara';release='20261219.1'
H=lambda b:hashlib.sha256(b).hexdigest()
def trigger(t,n,s):
 if not current(t):return
 for m,title in matches(t):
  if title in aliases(n) and m[1]==s:
   w=t[max(0,m.start()-76):m.end()+80].strip()
   if t.count(w)==1:return w
def code(v,w):return 'depara:'+H((v+'|'+w).encode())[:32]
def draw(frame):
 return dict(seed=seed,frame=sorted(frame),sample=random.Random(seed).sample(sorted(frame),2),metric='Both normal independent yes per sampled host, no replacement or redraw; hold remainder')
if __name__=='__main__':
 import duckdb as d
 d.sql('set threads=1');frame={}
 for line in open('hits'):
  if not line.startswith('bund/'):continue
  v,*_,z=line.split();b,s=z.split('#par:')
  [(t,n)]=d.execute(f"select text,title from '{P}/provisions.parquet' cross join '{P}/acts.parquet' a where prov_id=? and a.act_id=?",[v,b]).fetchall()
  w=trigger(t,n,s);assert w;frame[code(v,w)]=[v,z]
 assert len(frame)==3;print(json.dumps(dict(draw(frame),provisions=frame),sort_keys=True))
