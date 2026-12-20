"""Anonymous pre-grading commitments for a second (confirmation) seed."""
import json,subprocess,sys,hashlib
from pathlib import Path as P
from holdout1 import fresh
assert __debug__ and sys.argv[1:] in (['--freeze'],[])
H=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda v:json.dumps(v,sort_keys=True,separators=(',',':')).encode()+b'\n'
def check(p,data):
 if sys.argv[1:]:
  with open(p,'xb') as f:f.write(data)
 else:assert P(p).read_bytes()==data
packets={};old=set()
for a in map(json.loads,P('marks.jsonl').read_bytes().splitlines()):
 i=a['original_id'];t=a['family'];old.update(a['inputs'].values());k=int(H(('confirmation:'+i).encode()),16)
 d,n,p,_=fresh(t,k)
 for r in (n,p):
  b=enc([t,d,r]);z=H(b);assert z not in packets;packets[z]=b
assert len(packets)==466 and old.isdisjoint(packets)
wire=b''.join(packets[z] for z in sorted(packets));commit={}
for name in ['runs','cuts']:
 out=subprocess.run([sys.executable,'-I','-B','panel1.py',name],input=wire,capture_output=True,check=True,timeout=20).stdout
 assert len(out.splitlines())==466
 token=H(('blind-0610-'+name).encode())[:12];f='pred-'+token+'.jsonl';check(f,out);commit[f]=H(out)
check('commit.json',enc(dict(outputs=commit,packet=H(wire),engines=H(P('PINS').read_bytes()),construction=H(P('holdout1.py').read_bytes()))))
print('confirmation commitments',commit)
