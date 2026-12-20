"""Metamorphic controls; only in fresh stage. Restore the original even on failure."""
import os,subprocess as sp
from pathlib import Path as P
os.chdir('stage')
def lean(where,*args):
 return sp.run(['lean','-j1','-DwarningAsError=true',*args],cwd=where,text=True,capture_output=True,
  timeout=60,env=dict(os.environ,LEAN_PATH=str(P(where).absolute())))
def need(b,m):
 if not b: raise RuntimeError(m[:700])
def test(module,was,now,want):
 path=P('new')/(module+'.lean');obj=path.with_suffix('.olean')
 original=path.read_text();old=obj.read_bytes();need(original.count(was)==1,was)
 try:
  path.write_text(original.replace(was,now))
  c=lean('new','-o',obj.name,path.name);need(c.returncode==0,c.stdout+c.stderr)
  k=sp.run(['leanchecker','-v',module],cwd='new',text=True,capture_output=True,timeout=60,
   env=dict(os.environ,LEAN_PATH=str(P('new').absolute())))
  need(k.returncode==0 and 'replaying '+module in (k.stdout+k.stderr).splitlines(),k.stdout+k.stderr)
  if module=='Certificates':
   r=lean('new','CertificateTheorems.lean');need(r.returncode==0,r.stdout+r.stderr)
  c=lean('.','--run','tool/Compare.lean')
  need(c.returncode!=0 and ('uncaught exception: '+want) in c.stderr.splitlines(),c.stderr[-700:]+c.stdout[-200:])
  print('accepted by kernel; refused:',want)
 finally:path.write_text(original);obj.write_bytes(old)
test('CertificateTheorems','decide (a ≠ b) = true ↔ ¬a = b','decide (a = b) = true ↔ a = b','difference same_spec/type')
test('CertificateTheorems','same_spec (a b : Int)','same_spec {a b : Int}','difference same_spec/type')
test('Certificates','| [8,a,b] => some (decide (a ≠ b))','| [8,a,b] => some (decide (a = b))','difference vote/body')
head=P('new/MigrationReview.lean').read_text().split('#assert_statement ',1)[0]
def reject(cmd,msg):
 path=P('new/Negative.lean'); need(not path.exists(),'stage contaminated')
 try:
  path.write_text(head+cmd+'\n');r=lean('new',path.name);out=r.stdout+r.stderr
  need(r.returncode!=0 and out.count('error:')==1 and 'error: '+msg in out,out)
  print('live refused:',msg)
 finally:path.unlink(missing_ok=True)
reject('#assert_live Juris.replay_spec via Hit.Juris_from_state','refutation only, not live: Juris.replay_spec')
reject('#assert_live Juris.from_trace via Hit.Juris_from_state','wrong domain for Juris.from_trace')
reject('theorem impossible (x : Nat) (_ : x < x) : x=x := rfl\n#assert_live impossible via Hit.Juris_void_spec','wrong domain for impossible')
reject('axiom shortcut : canApply% Juris.from_trace\n#assert_live Juris.from_trace via shortcut','shortcut depends on shortcut')
