from pathlib import Path
from hashlib import sha256
import gzip,time,json,os
import subprocess

def wait():
 while os.getloadavg()[0]>=87:time.sleep(12)
def path(u,f):
 import hashlib
 return hashlib.blake2b((u+'\0'+f).encode(),digest_size=16).hexdigest()
def rows(p):
 with gzip.open(p,'rt') as f:
  for l in f:yield json.loads(l)
def build():
 wait();start=time.process_time();paths=[Path('frame')/('b%03d'%i) for i in range(78)]
 while not all(p.with_suffix('.json').exists() for p in paths):time.sleep(12)
 pin=sha256(b''.join(p.with_suffix('.json').read_bytes() for p in paths)).hexdigest();key=Path('sort.json');t=Path('unpacked')
 if key.exists():assert json.loads(key.read_bytes())['pin']==pin;return
 n=sum(json.loads(p.with_suffix('.json').read_bytes())['file'] for p in paths)
 with t.open('wb') as f:
  for p in paths:
   wait()
   with gzip.open(p.with_suffix('.rows.gz'),'rb') as g:
    for line in g:
     assert line[0:2]==b'["' and line[34:37]==b'","' and line[69:72]==b'","' and line[104:106]==b'",'
     f.write(bytes.fromhex((line[2:34]+line[37:69]+line[72:104]).decode()))
 assert t.stat().st_size==n*48;print(n,flush=True);wait()
 subprocess.run(['./order'],check=True);Path('keys.tmp').replace('keys');t.unlink()
 key.write_text(json.dumps(dict(pin=pin,count=n,cpu=time.process_time()-start)));print('packed')
if __name__=='__main__':build()
