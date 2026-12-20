"""Batched standalone decisions for bounded comparison, not extraction or production.
Input typed normalized pairs (issue, rows) without expected answers. Batch or item
resource failure => unknown. No VM/compiled/native result accepted as a proof.
"""
from cert_more import head,extra,reflect,verify,T,root,digest,canonical
import resource,tempfile,os,subprocess,shutil,re,time
from logic import typecheck
from pathlib import Path

pre=head.replace('#print axioms checked','')+'''def bitOf {b : Bool} {P : Prop} (_ : b = true ↔ P) := b
'''

def run(file,limit):
 def lim():
  resource.setrlimit(resource.RLIMIT_CPU,(limit,limit+1))
  resource.setrlimit(resource.RLIMIT_CORE,(0,0))
  resource.setrlimit(resource.RLIMIT_FSIZE,(30<<20,30<<20))
 lean=Path(os.environ.get('JURIS_LEAN',Path.home()/'.elan/bin/lean'))
 with file.with_suffix('.log').open('w+') as f:
  with subprocess.Popen([str(lean),'-j1',str(file)],stdout=f,stderr=subprocess.STDOUT,cwd=root,preexec_fn=lim,env=dict(os.environ,LEAN_PATH='.')) as p:
   _,status,u=os.wait4(p.pid,0);p.returncode=os.waitstatus_to_exitcode(status);f.seek(0);txt=f.read(1<<20)
   return txt,dict(code=p.returncode,cpu=round(u.ru_utime+u.ru_stime,6),kb=u.ru_maxrss,program=digest(file.read_text()))

def batch(pairs,limit=20):
 assert pairs
 a=time.process_time();src=pre
 for k,r in pairs:
  op=T[k]['op'];typecheck(op,r);th,args=extra(op,r)
  src+=f'#reduce bitOf ({th} {args})\n'
 stats=[];unknown=[None]*len(pairs)
 def out(answers):return answers,dict(steps=stats,n=len(pairs),cpu=round(time.process_time()-a+sum(x['cpu'] for x in stats),6))
 with tempfile.TemporaryDirectory(dir=root) as td:
  p=Path(td)/'Solve.lean';p.write_text(src)
  ans,s=run(p,limit);stats.append(s);lines=ans.splitlines()
  if s['code'] or len(lines)!=len(pairs) or set(lines)-{'true','false'}:
   s['stage']='reduction';return out(unknown)
  bits=[l=='true' for l in lines];src=head
  for i,((k,r),bit) in enumerate(zip(pairs,bits)):
   src+=reflect(k,r,bit,digest([i,k,r]))
  p=Path(td)/'Certify.lean';p.write_text(src);txt,s=run(p,limit);stats.append(s)
  try:
   assert s['code']==0
   verify(txt,len(pairs))
  except Exception:
   s['stage']='proof';return out(unknown)
  return out(bits)

if __name__=='__main__':
 from bridge import controls
 from random import Random
 data=[((k,r),bool(i)) for k,v in T.items() if v['op'] not in ('record','reader') for i,r in enumerate(controls(k))]
 Random(5).shuffle(data);ans,s=batch([p for p,y in data]);print(s)
 assert ans==[y for p,y in data]
 (root/'independent.json').write_text(canonical(s))
