"""Controlled joint error: negate the flag AND the property, not the external panel."""
from witness import exercise,pinned,Path,subprocess,H
import os,tempfile,shutil
cwd=Path.cwd()
files='Sequence Cells Civil Page Numbering Bounds Calendar Week Main Packets Library Certificates GeneralTheorems CertificateTheorems ClaimTheorems DispatchTheorems Audit Review'
rows=pinned(Path('panel.json').read_bytes(),'lawspec')
with tempfile.TemporaryDirectory(dir=cwd) as tmp:
 try:
  os.chdir(tmp)
  for f in files.split():shutil.copy(cwd/(f+'.lean'),'.')
  os.symlink(cwd/'release','release')
  p=Path('Calendar.lean'); p.write_text(p.read_text().replace(':= badDate',':= !badDate').replace('¬greg','greg'))
  p=Path('ClaimTheorems.lean'); p.write_text(p.read_text().replace('  calendar_spec _ _ _','  by simp [Calendar.flag,Calendar.deviation,← Bool.not_eq_true,calendar_spec]'))
  for f in files.split():
   subprocess.run(['lean','-j1','-o',f+'.olean','-c',f+'.c',f+'.lean'],timeout=40,check=True)
  subprocess.run(['bash',cwd/'link'],timeout=20,check=True)
  print('Joint change passed theorem and dispatch checks in isolation; not the pinned release.')
  # Check all 19 calendar results directly; a parser error is NOT a controlled inversion.
  vals=[r for r in rows if r[-2][0]==5]
  data=''.join('@ '+sha+'\n'+span+' '+','.join(map(str,fields[1:]))+'\n' for i,card,sha,a,b,span,fields,_ in vals)
  out=subprocess.run(['./printed','cal'],input=data,text=True,capture_output=True,timeout=10,check=True).stdout.splitlines()
  assert out.pop()=='end cal 19'
  assert all(line.split()[:2]==[r[5],str(int(not r[-1]))] for r,line in zip(vals,out,strict=True))
  try:exercise(rows)
  except ValueError as e:
   if str(e)!='unmet guard or verdict drift':raise
   print('19/19 calendar verdicts inverted; external witness refused the twin')
  else:raise RuntimeError('survived')
 finally:os.chdir(cwd)
