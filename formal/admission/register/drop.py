from pathlib import Path as P
import json,gzip,subprocess as sp,os,re,sys,time,hashlib
r=P('proofs/register');H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
A={z['id']:z for f in ['second','relay']for z in map(json.loads,(r/(f+'.jsonl')).read_text().splitlines()) if z['hyp']};C=json.loads((r/'counter.json').read_text());groups={}
for k,(f,_) in C.items():groups.setdefault(f,[]).append(k)
for f,keys in groups.items():
 if len(sys.argv)>2 and f not in sys.argv[2:]: continue
 s=(r/(f+'.lean')).read_text(); s='import Lean\n'+s
 if f=='Witness': s+='\nnamespace Audit\n'
 s+='\n'+(r/'Drop.txt').read_text()+'\n'
 code=r/('Neg'+f+'.txt')
 if not code.exists():
  if sys.argv[1]=='probe':
   s+='\n'.join('#check (dropOf '+k.replace('.',' ')+')' for k in keys)
  else:continue
 else:s+=code.read_text()
 p=r/('Neg'+f+'.lean');p.write_text(s+'\n');log=p.with_suffix('.log');print(p,flush=True)
 a=sp.run(['timeout','140',os.path.expanduser('~/.elan/bin/lean'),'+leanprover/lean4:v4.35.0','-j1',str(p)],stdout=sp.PIPE,stderr=sp.STDOUT);log.write_bytes(a.stdout);print(a.returncode,a.stdout.count(b'error:'),flush=True)
