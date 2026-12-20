"""DIMACS atom i+1 for Lean atom i; one reserved variable. RUP/deletions only."""
from kernel_vote import run, typecheck,extra,root,digest,canonical,Path,tempfile,time,os,subprocess
import re,resource

def actions(path,n):
 index={i+1:i for i in range(n)};lines=[]
 for l in path.read_text().splitlines():
  i,code,*xs=l.split();i=int(i);assert int(xs.pop())==0;xs=list(map(int,xs))
  if code=='d':continue
  xs=[int(code)]+xs;j=xs.index(0);h=[index[a] for a in xs[j+1:]]
  assert i not in index and all(abs(a)>=2 for a in xs[:j])
  ls='['+','.join(f'({abs(a)-1},{str(a>0).lower()})' for a in xs[:j])+']'
  index[i]=len(index);lines.append(f'({ls},{h})')
  if not j:break
 return '['+', '.join(lines)+']'

def certify(cs,limit=10,tamper=False):
 start=time.process_time();st=[]
 def finish(b):return dict(bit=b,stats=st,cpu=round(time.process_time()-start+sum(x['cpu'] for x in st),6))
 r=[[str(t) for t in row] for row in cs];assert cs==typecheck('sat',r)
 args=extra('sat',r)[1];f=digest(r);prog='import Juris.Certificate\nopen Juris\nset_option maxRecDepth 4096\nset_option maxHeartbeats 2000000\n'
 data=f'p cnf {1+max(abs(i) for row in cs for i in row)} {len(cs)}\n'+''.join(' '.join(str(i+(1 if i>0 else -1)) for i in row)+' 0\n' for row in cs)
 with tempfile.TemporaryDirectory(dir=root) as d:
  l=Path(d)/'trace';p=Path(d)/'Check.lean';tmp=Path(d)/'witness'
  def lim():
   resource.setrlimit(resource.RLIMIT_CPU,(limit,limit+1));resource.setrlimit(resource.RLIMIT_CORE,(0,0));resource.setrlimit(resource.RLIMIT_FSIZE,(2097152,2097152))
  cad=os.environ.get('JURIS_CADICAL',Path.home()/'.elan/toolchains/leanprover--lean4---v4.35.0/bin/cadical')
  with tmp.open('w') as fd, subprocess.Popen([str(cad),'--lrat','--no-binary','-q','-',str(l)],stdin=subprocess.PIPE,stdout=fd,text=True,preexec_fn=lim) as q:
   q.stdin.write(data);q.stdin.close();_,status,u=os.wait4(q.pid,0);q.returncode=os.waitstatus_to_exitcode(status)
  st.append(dict(code=q.returncode,cpu=round(u.ru_utime+u.ru_stime,6),kb=u.ru_maxrss))
  if q.returncode not in (10,20):return finish(None)
  b=q.returncode==20
  if b:
   try:act=actions(l,len(cs))
   except Exception:return finish(None)
   if tamper:act='[([], [0])]' 
   prog+=f'theorem q_{f} : ¬∃ v, holds {args} v := from_trace _ {act} (by decide +kernel)\n'
  else:
   yes=[int(t)-1 for a in tmp.read_text().splitlines() if a.startswith('v ') for t in a[2:].split() if int(t)>0]
   if tamper:yes=[]
   prog+=f'theorem q_{f} : ∃ v, holds {args} v := from_state _ (fun i => decide (i ∈ {yes})) (by decide +kernel)\n'
  prog+=f'#print axioms q_{f}\n';p.write_text(prog);txt,s=run(p,limit);st.append(s)
  ok=s['code']==0 and re.fullmatch("'q_"+f+"' (?:depends on axioms: \\[(?:propext|Classical.choice|Quot.sound|, )+\\]|does not depend on any axioms)",' '.join(txt.split()))
  if not ok and os.environ.get('TRACE_ERRORS'):print(txt[:1000])
  return finish(b if ok else None)

if __name__=='__main__':
 tests=[[[1],[-1]],[[1,2],[1,-2],[-1,2],[-1,-2]],[[1],[-1,2],[-2,3]]]
 out=[certify(cs,tamper=t) for t in (False,True) for cs in tests];print([x['bit'] for x in out],sum(x['cpu'] for x in out))
 assert [x['bit'] for x in out]==[True,True,False,None,None,None];(root/'trace_checks.json').write_text(canonical(out))
