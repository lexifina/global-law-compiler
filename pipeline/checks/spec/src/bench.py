"""Run only the approved digest; no hits file opened. Keep compact stdout digests and receipts."""
from project import *
import os,subprocess
pin='08c8995e5ff9088456fc91457aa1a7fa4a7dd170d9c00c2f97298821439fdad8'
def digest(f):
 with open(f,'rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
def run(mode):
 src=mode+'.wire'; dst=mode+'.result'; assert mode in modes and __debug__
 inputs=digest(src)
 with open('printed','rb') as binary, open(src,'rb') as inp, open(dst,'wb') as out:
  fd=binary.fileno(); exe='/proc/self/fd/'+str(fd)
  assert digest(exe)==pin
  before=resource.getrusage(resource.RUSAGE_CHILDREN);start=time.monotonic()
  subprocess.run([exe,mode],stdin=inp,stdout=out,pass_fds=(fd,),check=True,timeout=600)
  wall=time.monotonic()-start;after=resource.getrusage(resource.RUSAGE_CHILDREN)
  assert digest(exe)==pin
 assert inputs==digest(src)
 res=dict(mode=mode,inputs=inputs,program=pin,stdout=digest(dst),wall=wall,users=after.ru_utime-before.ru_utime,sys=after.ru_stime-before.ru_stime)
 print(mode,wall,res['users'],res['sys'],flush=True);Path(mode+'.bench.json').write_text(json.dumps(res)+'\n')
if __name__=='__main__':
 assert json.loads(Path('projection.json').read_text())['provisions']==5261343
 for m in sys.argv[1:] or modes:run(m)
