from pathlib import Path
import subprocess

def run(name,text):
 f=Path(name+'.lean');f.write_text(text+'\n')
 return subprocess.run(['lean','-j1','-o',name+'.olean',str(f)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=30)
def bad(tag,text,reason):
 r=run('RedDriver',text)
 if r.returncode!=1 or reason not in r.stdout:raise ValueError(tag,r.stdout[:500])
 print('refused',tag,reason)
try:
 for tag,src,why in [
  ('axiom','axiom extra : Nat','is an axiom'),('opaque','opaque extra : Nat := 1','is opaque'),
  ('foreign','@[extern "extra"] def extra : Nat := 1','@[extern]'),
  ('swap','def b := 2\n@[implemented_by b] def a : Nat := 1','@[implemented_by]'),
  ('hole','theorem bogus : False := by sorry','depends on sorryAx'),
  ('indirect','import ClaimTheorems\ndef extra := 1','unaudited import')]:
  r=run('RedSpec',src)
  if r.returncode:raise ValueError(tag,r.stdout[:500])
  bad(tag,'import Audit\nimport RedSpec\n#assert_spec_module RedSpec',why)
 base='import Audit\nimport Calendar\n#assert_spec_module Civil\n#assert_spec_module Calendar\n'
 bad('definition in proof',base+'def hidden := True\ntheorem test : hidden := True.intro\n#assert_statement test','mentions unchecked hidden')
 for tag,prem,proof in [('vacuous','(no : False)','no.elim'),('answer premise','(h : Calendar.flag x = true ↔ Calendar.deviation x)','h'),('free value','','Juris.calendar_spec _ _ _')]:
  if tag=='free value':
   body='theorem test (x : Calendar.Input) (z : Nat) : Calendar.flag x = true ↔ Calendar.deviation x := by simp [Calendar.flag,Calendar.deviation,Juris.badDate,Juris.greg]; omega'
  else:body=f'theorem test (x : Calendar.Input) {prem} : Calendar.flag x = true ↔ Calendar.deviation x := {proof}'
  bad(tag,base+body+'\n#assert_implementation Calendar.flag against Calendar.deviation via test','need exactly')
 for tag,src,why in [('empty domain','Empty','no inhabited domain'),('impossible input','False','propositional input')]:
  r=run('RedSpec',f'def redflag (_ : {src}) := true\ndef redrel (_ : {src}) := True')
  if r.returncode:raise ValueError(tag,r.stdout[:500])
  bad(tag,'import Audit\nimport RedSpec\n#assert_spec_module RedSpec\n'+f'theorem test (x : {src}) : redflag x = true ↔ redrel x := by simp [redflag,redrel]\n#assert_implementation redflag against redrel via test',why)
 r=run('RedSpec','def a : Bool := true\ndef b : Bool := true\n@[csimp] theorem swap : a = b := rfl')
 if r.returncode:raise ValueError(r.stdout[:500])
 bad('csimp','import Audit\nimport RedSpec\n#assert_spec_module RedSpec','compiler substitution')
 driver=Path('Review.lean').read_text().replace('evaluate "cal"','evaluate "band"')
 bad('dispatch',driver,'dispatch must state')
finally:
 for name in ['RedSpec','RedDriver']:
  for ext in ['.lean','.olean','.olean.server','.olean.private','.ilean','.ir']:Path(name+ext).unlink(missing_ok=True)
