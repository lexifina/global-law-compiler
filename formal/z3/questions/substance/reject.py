"""Dependency challenges. Negative tests temporary, never part of the trusted import closure."""
from certify import *
import tempfile
D=root/'substance';src=(D/'Transitions.lean').read_text()
# No opaque claim counts as a proof. A dependent replay MUST break for each substitution.
changes={
'old endpoint':('open Juris','open Juris\nopaque follow : List Bool → Bool → Bool'),
'day count':('theorem turn','opaque ordinal : Nat → Nat → Nat → Nat\ntheorem turn'),
'gate':('g && !b)::st','g && b)::st'),
'negation':('then !w else w','then w else w'),
'rollover':('Elapsed (y+1) 1 1 (n+1)','Elapsed (y+1) 1 1 n'),
'closed edge':('Agrees ss v (v::t)) ↔ follow ss false = false','Agrees ss v (v::t)) ↔ follow ss false = true')}

def build(entries):
 # self-contained namespace per altered proof, trim unrelated material
 start='import substance.Transitions\n';lines=[];names=[]
 for j,(label,(a,b)) in enumerate(entries):
  assert src.count(a)==1,a
  c=src.replace(a,b).replace('import Juris\n','')
  if label=='closed edge':c=c.replace('v ↔ follow ss false = false','v ↔ follow ss false = true')
  if label in ('old endpoint','negation','closed edge'):
   c=c.split({'old endpoint':'theorem only','negation':'theorem only','closed edge':'/- A nested'}[label])[0]+'\nend Transition\n'
  elif label=='gate':c='namespace Transition\nopen Juris\nmutual\n inductive Node'+c.split('mutual\n inductive Node')[1].split('/- An independent')[0]+'\nend Transition\n'
  else:
   c='namespace Transition\nopen Juris\n'+c[c.index('/- An independent'):]
   if label=='day count':c=c.split('theorem annual')[0]+'\nend Transition\n'
   else:c=c.split('theorem daysPos')[0]+'open Transition\n'+c[c.index('theorem elapsedOrdinal'):c.index('theorem inMonth')]+'end Transition\n'
  names.append(label);lines.append(start.count('\n')+1);start+=c.replace('namespace Transition',f'namespace Variant{j}').replace('end Transition',f'end Variant{j}')
 lines.append(start.count('\n')+1)
 with tempfile.TemporaryDirectory(dir=D) as tmp:
  p=Path(tmp)/'Wrong.lean';p.write_text(start)
  t=resource.getrusage(resource.RUSAGE_CHILDREN);r=subprocess.run([str(Path.home()/'.elan/bin/lean'),'-j1',str(p.relative_to(root))],cwd=root,env=dict(os.environ,LEAN_PATH='.'),capture_output=True,text=True,timeout=140)
  u=resource.getrusage(resource.RUSAGE_CHILDREN);cpu=u.ru_utime+u.ru_stime-t.ru_utime-t.ru_stime;errs=re.findall(r'Wrong.lean:(\d+):\d+: error[^:]*: ([^\n]*)',r.stdout)
  assert r.returncode==1 and errs,(r.returncode,r.stdout[:600]);by={}
  for lo,hi,n in zip(lines,lines[1:],names):
   subset=[(int(k)-lo,v[:135]) for k,v in errs if lo<=int(k)<hi];assert subset,(n,errs[:4]);by[n]=subset[0]
   assert not any(x in v.lower() for _,v in subset for x in ('unexpected token','unknown namespace','heartbeats','recursion depth','invalid field','invalid import','unexpected identifier','unknown','ambiguous','failed to synthesize','invalid end','already been declared','invalid option')),(n,subset[:3])
  print(round(cpu,4),by);return dict(cpu=cpu,maxrss=u.ru_maxrss,errors=by,source=digest(start))

if __name__=='__main__':
 entries=list(changes.items());stats=[build(entries)];(D/'reject.json').write_text(canonical(stats))
