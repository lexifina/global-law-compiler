"""Controlled failures only: change expectation AND program; never change the outside controls."""
from verify import *
import os,tempfile,shutil
home=Path.cwd(); root=home.parent
files='Sequence Cells Civil Page Numbering Bounds Calendar Week Main Packets Library Certificates GeneralTheorems CertificateTheorems ClaimTheorems DispatchTheorems Audit Review'
def alteration(name):
 p=Path(name+'.lean');s=p.read_text();need(s.count('def flag')==s.count('def deviation')==1,'defs')
 p.write_text(s.replace('def flag','def flag0').replace('def deviation','def prop0').replace('end '+name,'''
def flag (x : Input) := !flag0 x
def deviation (x : Input) : Prop := ¬prop0 x
end '''+name))
 p=Path('ClaimTheorems.lean');s=p.read_text()
 for k,v in [('flag','flag0'),('deviation','prop0'),('correct','original')]:s=s.replace(name+'.'+k,name+'.'+v)
 p.write_text(s+f'''
theorem {name}.correct (x : {name}.Input) : {name}.flag x = true ↔ {name}.deviation x := by
  simp [{name}.flag,{name}.deviation,← Bool.not_eq_true,{name}.original]
''')
def votes(mode,ex,items,mut):
 data=''.join('@ '+s+'\n'+k+' '+comma(xs)+'\n' for k,s,xs,v in items)
 out=subprocess.run([ex,mode],input=data,capture_output=True,text=True,timeout=10,check=True)
 lines=out.stdout.splitlines();need(not out.stderr and lines.pop()==f'end {mode} {len(items)}','end')
 for line,(k,s,xs,v) in zip(lines,items,strict=True):
  need(line==f'{k} {int(mut^v)} {mode} edition=formal-bulk-v2/snapshot/{s} day=unknown subject=extracted-facts completeness=copy-unverified reading=printed savings=all-unchecked','prediction')
 return H(out.stdout.encode())
def trial(modes,rows):
 panel=json.loads(pinned('../panel.json',PANEL));pinned('../printed',OLD)
 with tempfile.TemporaryDirectory(dir=home) as tmp:
  try:
   os.chdir(tmp);os.environ['LEAN_PATH']='.'
   for f in files.split():shutil.copy(root/(f+'.lean'),'.')
   os.symlink(root/'release','release')
   for m in modes:alteration(MOD[m])
   for f in files.split():
    subprocess.run(['lean','-j1','-DwarningAsError=true','-o',f+'.olean','-c',f+'.c',f+'.lean'],timeout=45,check=True)
   subprocess.run(['bash',root/'link'],timeout=25,check=True)
   print('Joint mutation passed dispatch and theorem checks',modes)
   for m in modes:
    tag={'cal':5,'week':11,'band':2,'seq':1}[m]
    for source,items in [('control',[(span,s,xs[1:],v) for _,_,s,_,_,span,xs,v in panel if xs[0]==tag]),('fragments',[(ID(r),r['file'],*fact(r)) for r in rows if r['mode']==m])]:
     if not items:need(m=='seq' and source=='control','coverage');continue
     old=votes(m,root/'printed',items,False);bad=votes(m,'./printed',items,True);need(old!=bad,'identical')
     print('all inverted',m,source,len(items),'yes before',sum(v for *_,v in items),old,bad)
  finally:os.chdir(home)
if __name__=='__main__':
 trial(['seq','band','week'],load());trial(['cal'],load()) # Week uses Calendar as a guard: keep that intact when testing Week.
