"""Counterfactual enabling constraints on citation graphs, not actual dependencies."""
import json,sys,resource,subprocess,time,hashlib,os,itertools
from pathlib import Path

def sha(x):return hashlib.sha256(json.dumps(x,separators=(',',':')).encode()).hexdigest()
def unique(xs):return list(dict.fromkeys(xs))
def probes():
 for n in [4,20,100,500,2000,8000]:
  yield 'chain',n,[(i,i+1) for i in range(n-1)]
  yield 'fork',n,[(i//2,i) for i in range(1,n)]
 for c in json.load(open('sizes.json')):
  es=unique((x,y) for x,y in c['edges'] if x!=y)
  ix={v:i for i,v in enumerate(unique(itertools.chain.from_iterable(es)))}
  if ix:yield c['cc'],len(ix),[(ix[x],ix[y]) for x,y in es]

def walk(edges,src,dst):
 adj={}
 for a,b in edges:adj.setdefault(a,[]).append(b)
 seen={src};stack=[src]
 while stack:
  v=stack.pop()
  if v==dst:return True
  for w in adj.get(v,[]):
   if w not in seen:stack.append(w);seen.add(w)
 return False

def cases():
 for name,n,edges in probes():
  for count,ms in [('single','walk quantify eager sparse lazy'),('several','walk rebuild incremental cores')]:
   pair=[(0,n-1)] if name in ('chain','fork') else [edges[0]]
   if count=='several':
    pair=unique([(0,n-1),(n-1,0)]+list(edges[:15])+[(b,a) for a,b in edges[:15]])
   for m in ms.split():yield m,name,n,count,edges,pair

def decide(m,n,es,qs):
 if m=='walk':return dict(ys=[walk(es,i,j) for i,j in qs])
 import z3 as z
 def val(q):
  return None if q==z.unknown else q==z.unsat
 s=z.Solver()
 x=z.BoolVector('binds',n)
 def edge(a,b):return z.Implies(x[a],x[b])
 i,j=qs[0]
 if m=='quantify':
  # Least relation containing these facts suffices. There is an extension to all integers:
  # all extra pairs false, propagation only along the listed edges.
  R=z.Function('R',z.IntSort(),z.IntSort(),z.BoolSort());H=z.Function('H',z.IntSort(),z.BoolSort())
  a,b=z.Ints('a b');s.add(z.ForAll([a,b],z.Implies(z.And(R(a,b),H(a)),H(b))))
  s.add([R(a,b) for a,b in es]);s.add(H(i),z.Not(H(j)))
  return dict(ys=[val(s.check())])
 if m=='eager':
  E=set(es)
  for a in range(n):
   s.add([z.Implies(z.BoolVal((a,b) in E),edge(a,b)) for b in range(n)])
  s.add(x[i],z.Not(x[j]));return dict(ys=[val(s.check())])
 if m=='lazy':
  s.add(x[i],z.Not(x[j]));k=0;rounds=0
  while True:
   rounds+=1;v=val(s.check())
   if v!=False:break
   md=s.model();on={a for a in range(n) if z.is_true(md.eval(x[a],model_completion=True))}
   bad=[edge(a,b) for a,b in es if a in on and b not in on]
   if not bad:break
   s.add(bad);k+=len(bad);assert k<=len(es)
  return dict(ys=[v],loops=rounds,instantiated=k)
 def load(s):s.add([edge(a,b) for a,b in es])
 if m=='cores':
  labels={z.Bool('e%d'%k):e for k,e in enumerate(es)}
  for k,e in labels.items():s.assert_and_track(edge(*e),k)
 elif m!='rebuild':load(s)
 ys=[];lengths=[]
 for i,j in qs:
  if m=='rebuild':s=z.Solver();load(s)
  y=val(s.check(x[i],z.Not(x[j])));ys.append(y)
  if m=='cores' and y:
   core=[labels[k] for k in s.unsat_core() if k in labels];assert walk(core,i,j)
   lengths.append(len(core))
 return dict(ys=ys,core=lengths)

def run(path):
 path=Path(path);seen={j['hash'] for j in map(json.loads,path.open())} if path.exists() else set()
 for m,src,n,mode,es,qs in cases():
  h=sha([m,src,n,mode,es,qs])
  if h in seen:continue
  while os.getloadavg()[0]>=88:time.sleep(10)
  def lim():
   R=resource.setrlimit;R(resource.RLIMIT_CPU,(3,4));R(resource.RLIMIT_CORE,(0,0));R(resource.RLIMIT_AS,(1200<<20,1200<<20))
  with subprocess.Popen([sys.executable,'-B','many.py',h],stdout=subprocess.PIPE,preexec_fn=lim) as p:
   raw=p.stdout.read();_,status,u=os.wait4(p.pid,0);p.returncode=os.waitstatus_to_exitcode(status)
  v=json.loads(raw) if not p.returncode else dict(ys=[None]*len(qs))
  out=dict(hash=h,m=m,name=src,n=n,mode=mode,edges=len(es),cpu=round(u.ru_utime+u.ru_stime,6),kb=u.ru_maxrss,rc=p.returncode,**v)
  assert len(v['ys'])==len(qs) and all(y is None or y==walk(es,i,j) for y,(i,j) in zip(v['ys'],qs))
  with path.open('a') as f:f.write(json.dumps(out,separators=(',',':'))+'\n')
if __name__=='__main__':
 if len(sys.argv)==1:run('many.jsonl')
 else:
  for m,src,n,mode,es,qs in cases():
   if sha([m,src,n,mode,es,qs])==sys.argv[1]:print(json.dumps(decide(m,n,es,qs)));break
  else:raise ValueError('bad id')
