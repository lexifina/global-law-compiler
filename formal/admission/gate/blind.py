import json,sys,hashlib,time,tempfile,gzip,subprocess
from pathlib import Path as P
b=P(__file__).resolve().parent
assert hashlib.sha256((b/'trusted.sha').read_bytes()).hexdigest()=='1b5af8d7204e33ef44e0fa1675b7364dd4accb7ee751eda438cdc29d19f58f91'
with gzip.open(b/'hidden3.audit.gz','xt') as out,tempfile.TemporaryDirectory(dir=b) as tmp:
 for idx,x in enumerate(map(json.loads,(b/'hidden3.jsonl').open()),1):
  start=time.monotonic();c=x['card'];p=x['program'];cf=P(tmp)/'c.json';pf=P(tmp)/('x.lean' if c.get('kind')=='Lean' else 'x.smt2');cf.write_text(json.dumps(c));pf.write_text(p)
  a=subprocess.run([str(b/'run'),str(pf),str(cf)],text=True,capture_output=True,timeout=125)
  try:r=json.loads(a.stdout)
  except Exception:r=dict(result='FAIL',codes=['UNKNOWN'],evidence=a.stdout[:70])
  assert (r['result']=='PASS')==(a.returncode==0);dt=round(time.monotonic()-start,4)
  print(json.dumps(dict(idx=idx,returncode=a.returncode,seconds=dt,r=r)),file=out);print(idx,'hidden3',r['result'],dt,','.join(r['codes']),flush=True)
assert idx==60
