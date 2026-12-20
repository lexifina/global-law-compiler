"""Private regression runner. Cache only verified driver replies, never a claimed answer."""
import os,sys,hashlib,hmac,gzip,secrets,fcntl,contextlib,subprocess,json,re
from pathlib import Path
from tempfile import NamedTemporaryFile

tc='+leanprover/lean4:v4.35.0'
local=Path('.readback');macfile=local/'secret'
def tool(*argv):
 return subprocess.check_output([Path.home()/'.elan/bin/lean',tc,*argv]).strip()

def stamp():
 toolroot=Path(os.fsdecode(tool('--print-prefix')));lib=toolroot/'lib/lean';juris=Path('../formal')
 own=[Path(x) for x in ('readcache.py','extcheck.py','cert.py','strong.py','direct.sh','Readback.lean','../formal-bulk/lean.sh','../formal-bulk/Replay.lean')]
 files=own+[juris/'Juris.olean',juris/'Juris.lean',toolroot/'bin/lean',Path.home()/'.elan/bin/lean',lib/'libleanshared.so']
 for path in [juris/'Juris',lib/'Init',lib/'Std']:
  files.extend(f for f in path.rglob('*') if f.is_file())
 files.extend(f for f in lib.glob('*') if f.is_file() and (f.suffix=='.so' or f.name.startswith(('Init.','Std.'))))
 sig=hashlib.sha256(tool('--version')+sys.version.encode()+os.fsencode(toolroot))
 for f in sorted(set(files)):
  with f.open('rb') as inp:msg=hashlib.file_digest(inp,'sha256').digest()
  sig.update(os.fsencode(f)+b'\x00'+msg)
 return sig.hexdigest()

def require(p):
 if not p:raise ValueError('readback cache invariant')

@contextlib.contextmanager
def lock():
 require(__debug__ and sys.dont_write_bytecode)
 os.umask(0o077);local.mkdir(mode=0o700,exist_ok=True)
 st=local.lstat();require(local.is_dir() and not local.is_symlink() and st.st_uid==os.getuid() and not st.st_mode&0o077)
 with (local/'lock').open('ab') as f:
  fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
  if not macfile.exists():
   with macfile.open('xb') as w:w.write(secrets.token_bytes(32))
  require(not macfile.is_symlink() and not macfile.stat().st_mode&0o077)
  key=macfile.read_bytes();require(len(key)==32);yield key

def encode(key,revision,values):
 msg=gzip.compress(json.dumps([revision,sorted((m,v,b) for (m,v),b in values.items())],separators=(',',':')).encode(),compresslevel=2,mtime=0)
 return hmac.digest(key,msg,'sha256')+msg

def decode(key,revision,raw):
 tag,msg=raw[:32],raw[32:];require(hmac.compare_digest(tag,hmac.digest(key,msg,'sha256')))
 st,rows=json.loads(gzip.decompress(msg));require(st==revision);values={}
 for m,v,b in rows:
  require(m in ('direct','replay') and type(v)==str and b in ('1','0') and (m,v) not in values);values[m,v]=b
 return values

def commit(path,raw):
 f=NamedTemporaryFile(delete=False,dir=local)
 try:
  with f:f.write(raw);f.flush();os.fsync(f.fileno())
  os.replace(f.name,path)
 finally:Path(f.name).unlink(missing_ok=True)

DRIVERS=(('direct','.','direct.sh'),('replay','../formal-bulk','lean.sh'))
def fill(values,lines,mode,cwd,driver):
 todo=[v for v in lines if (mode,v) not in values]
 for j in range(0,len(todo),16000):
  batch=todo[j:j+16000];require(all(re.fullmatch(r'-?\d+(?: -?\d+)*',v,re.ASCII) for v in batch))
  prog=subprocess.run(['bash',driver],cwd=cwd,input='\n'.join(batch)+'\n',text=True,stdout=subprocess.PIPE,check=True,timeout=150)
  replies=prog.stdout.splitlines();require(len(batch)==len(replies))
  for line,b in zip(batch,replies):require(b in ('0','1'));values[mode,line]=b
 return len(todo)

def verify(roots):
 with lock() as key:
  revision=stamp();path=local/revision
  from extcheck import project
  from collections import Counter
  values=decode(key,revision,path.read_bytes()) if path.exists() else {};n=len(values)
  require('ukrun' not in roots and len(set(roots))==len(roots) and all(Path(d).is_dir() for d in roots))
  todo,stats=project(roots);reports=[]
  for mode,cwd,driver in DRIVERS:
   lines=[l for k,l in todo if k==mode];count=Counter();fresh=fill(values,lines,mode,cwd,driver)
   for line in lines:
    for (tag,k,b),uses in todo[mode,line].items():
     require(str(b)==values[mode,line]);count[tag+':'+k]+=uses
   reports.append((mode,len(lines),'vectors',fresh,'new',sum(count.values()),dict(count)))
  require(stamp()==revision)
  if n!=len(values):
   raw=encode(key,revision,values);require(decode(key,revision,raw)==values);commit(path,raw)
  print(revision,dict(stats));
  for report in reports:print(*report)
if __name__=='__main__':verify(sys.argv[1:])
