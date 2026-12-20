import json,hashlib,os,subprocess,sys
from pathlib import Path
if not __debug__:raise RuntimeError
def H(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def pins():
 assert H('plan35.sha')=='4406a571a06c0bebea9467a9ad557e45a071bae33bb0060011bb92091bf2f3de'
 for f in ['plan35.sha','shared13.sha','engine13.sha']:
  for l in open(f):
   h,p=l.split()
   if f=='plan35.sha' and p not in ('ops35.json','shared13.sha','engine13.sha'):continue
   assert H(p)==h

def lean(script):
 r=subprocess.run(['tool/bin/lean','-j1','--stdin'],env={'LEAN_PATH':str(Path('src/formal').resolve()),'PATH':str(Path('tool/bin').resolve())+':/usr/bin:/bin','HOME':os.environ['HOME']},capture_output=True,text=True,input='import Juris\nopen Juris\n'+script,timeout=50);assert not r.returncode and not r.stderr,(r.stdout+r.stderr)[:700];return r.stdout.splitlines()

def ev():
 pins();op=json.load(open('ops35.json'));assert len(op)==347
 def th(k):return 'gap_verified' if k=='gap' else k+'_spec'
 def term(k,v):
  body=str(tuple(v[0]))+' '+str(list(map(tuple,v[1]))) if k=='gap' else ' '.join(map(str,v))
  return 'view ('+th(k)+' '+body+')'
 names=sorted({th(k)for k,v in op.values()});assert len(names)==9
 ax=lean(''.join('#print axioms '+n+'\n' for n in names));assert len(ax)==9
 for n,x in zip(names,ax):
  h="'Juris."+n+"' ";assert x.startswith(h);z=x[len(h):];p='depends on axioms: ['
  assert z=='does not depend on any axioms' or z.startswith(p) and z.endswith(']') and set(z[len(p):-1].split(', '))<={'propext','Classical.choice','Quot.sound'}
 ts={i:term(*o) for i,o in op.items()};assert len(set(ts.values()))==347
 ans=lean('def view {b : Bool} {P : Prop} (_ : b = true ↔ P) : Bool := b\n'+''.join('#eval '+s+'\n' for s in ts.values()));assert len(ans)==len(ts) and set(ans)=={'true','false'}
 return {'script':H('eval35.py'),'ops':H('ops35.json'),'axioms':ax,'calls':{i:[t,y=='true']for (i,t),y in zip(ts.items(),ans)}}
if __name__=='__main__':
 x=json.dumps(ev(),sort_keys=True)+'\n';p=Path('out35.json')
 if sys.argv[1]=='emit':p.with_suffix('.new').write_text(x);p.with_suffix('.new').rename(p)
 else:assert p.read_text()==x
 print('347 calls; 9 axiom checks')
