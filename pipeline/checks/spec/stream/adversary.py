"""One good invocation, then unrelated leaves and invented paths."""
import os,subprocess,tempfile
from pathlib import Path
ref=Path('StreamReview.lean').read_text()
pre=ref.split('#assert_shell')[0]
line='#assert_shell Bridge entry Bridge.entry uses Bridge.present and Facts.run'
env=dict(os.environ,LEAN_PATH='.:../bound:..')
for case,rule,message in [
 ('positive',line,''),
 ('not-called',line.replace('Facts.run','Facts.pairs'),'no call from Bridge.present to Facts.pairs'),
 ('not-middle',line.replace('Bridge.present','Bridge.hex'),'no call from Bridge.hex to Facts.run'),
 ('not-frontier',line.replace('Facts.run','Bridge.provision'),'no call from Bridge.present to Bridge.provision'),
 ('outside',line.replace('Bridge.entry','Facts.ask'),'outside shell: Facts.ask'),
 ('own-leaf',line.replace('Bridge.present and Facts.run','Bridge.provision and Bridge.hex'),'unchecked calculation')]:
 with tempfile.TemporaryDirectory(dir=Path.cwd()) as d:
  p=Path(d)/'Route.lean';p.write_text(pre+rule+'\n')
  proc=subprocess.run(['lean','-j1','-DwarningAsError=true',str(p.relative_to(Path.cwd()))],env=env,text=True,capture_output=True,timeout=60)
  log=proc.stdout+proc.stderr
  if proc.returncode!=int(bool(message)) or message not in log:raise RuntimeError(log[-500:])
  print(case,message or 'pass')
