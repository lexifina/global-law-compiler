"""One resumable partition per tree. Run from compose with src frozen for the duration."""
from bulk import *
from survey import safe,queue
from hashlib import sha256

def vhash():return sha256(b''.join(p.read_bytes()for p in sorted(Path(__file__).parent.glob('*.py')))).hexdigest()
def run(directory,k,N):
 root=Path(directory);assert (root/'version').read_text().strip()==vhash()
 for i,x in enumerate(queue()):
  if i%N!=k:continue
  name=root/x['unit'];assert name.parent==root
  if name.with_suffix('.stats').is_file():continue
  print('Unit',x['unit'],time.ctime(),flush=True)
  try:runset(safe(x),name,True)
  except Exception as e:
   import traceback;traceback.print_exc();print('failed',x['unit']);continue
  assert (root/'version').read_text().strip()==vhash()
if __name__=='__main__':
 if len(sys.argv)==1:print(vhash())
 else:run(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
