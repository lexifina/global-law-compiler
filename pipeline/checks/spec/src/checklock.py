from count import table,check,data,Path
import tempfile,shutil,os,subprocess
files=[*Path().glob('*.lean'),*Path().glob('*.py'),'PRIOR.sha256','prior','lean-toolchain','panel.json','profile.lock','lines.csv','build','link','replay']
with tempfile.TemporaryDirectory(dir='.') as tmp:
 for f in files:os.symlink(Path(f).resolve(),Path(tmp)/Path(f).name)
 def refused(f,edit,why):
  target=Path(tmp)/f; target.unlink();target.write_bytes(edit(data(f)))
  p=subprocess.run(['python3','count.py'],cwd=tmp,text=True,capture_output=True,timeout=10)
  check(p.returncode==1 and why in p.stderr,(f,p.stderr[-350:]));print('refused',f,why)
  target.unlink();os.symlink(Path(f).resolve(),target)
 refused('Page.lean',lambda b:b+b'\n','line budget changed')
 refused('Civil.lean',lambda b:b.replace(b'9999',b'9998'),'profile changed')
 refused('lines.csv',lambda b:b.replace(b'242',b'241'),'line budget changed')
 refused('profile.lock',lambda b:b[1:],'profile changed')
 refused('Numbering.lean',lambda b:b+b'def free := 97\n','line budget changed')
