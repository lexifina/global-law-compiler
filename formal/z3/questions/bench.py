"""Reproducible decision probes. Time child including imports, not process waiting."""
import sys,os,json,resource as R,signal,subprocess as S,time
from pathlib import Path

def do(job,m,n,src):
 a=list(range(n)); edges=[]
 if src!='gen':
  r=next(x for x in json.load(open('sizes.json')) if x['cc']==src)
  a=r['numbers'][:n];edges=[(u,v) for u,v in r['edges'] if u<n and v<n]
 if job=='duplicate':
  if m=='set':return len(set(a))<len(a)
  if m=='pairs':return any(x==a[j] for i,x in enumerate(a) for j in range(i))
  if m=='z3':
   import z3 as z
   s=z.Solver();s.add(z.Distinct([z.IntVal(i) for i in a]));return str(s.check())=='unsat'
  if m=='cvc5':
   import cvc5 as c
   tm=c.TermManager();s=c.Solver(tm);s.setLogic('QF_LIA');s.assertFormula(tm.mkTerm(c.Kind.DISTINCT,*map(tm.mkInteger,a)));return s.checkSat().isUnsat()
 if job=='cycle':
  if src=='gen': edges=[(i,i+1) for i in range(n-1)]
  if m=='kahn':
   indeg=[0]*n;succ=[[] for _ in range(n)]
   for i,j in edges:succ[i].append(j);indeg[j]+=1
   q=[i for i,d in enumerate(indeg) if not d];seen=0
   while q:
    i=q.pop();seen+=1
    for j in succ[i]:
     indeg[j]-=1
     if not indeg[j]:q.append(j)
   return seen<n
  if m=='scc':
   import networkx as nx
   g=nx.DiGraph(edges);return any(len(t)>1 for t in nx.strongly_connected_components(g)) or nx.number_of_selfloops(g)>0
  if m=='asp':
   import clingo
   s=clingo.Control(['--warn=none']);s.add('base',[],''.join('e(%d,%d).'%x for x in edges)+'r(X,Y):-e(X,Y). r(X,Z):-r(X,Y),e(Y,Z). ok:-r(X,X). :- not ok.');s.ground([('base',[])]);return s.solve().satisfiable
  import z3 as z
  s=z.SolverFor('QF_IDL') if m=='idl' else z.Solver();v=z.IntVector('v',n);s.add([v[i]-v[j]<=-1 for i,j in edges]);return inv(s.check())
 if job=='gap': # adjacent bands 0..n*100-1. No gap.
  if m=='sweep':
   k=0
   for i in range(n):
    if 100*i>k:return True
    k=100*i+100
   return k<100*n
  if m=='scan':return any(all(not 100*i<=x<100*(i+1) for i in range(n)) for x in range(100*n))
  if m=='asp':
   import clingo
   s=clingo.Control();s.add('base',[],f'b(0..{n-1}). d(0..{100*n-1}). in(X):-b(I),X=100*I..100*I+99. gap:-d(X),not in(X). :- not gap.');s.ground([('base',[])]);return s.solve().satisfiable
  import z3 as z
  s=z.Solver();x=z.Int('x');s.add(x>=0,x<100*n)
  if m=='exists':s.add(z.Not(z.Exists([i:=z.Int('i')],z.And(i>=0,i<n,x>=100*i,x<100*(i+1)))))
  elif m=='div':s.add(z.Or(x/100<0,x/100>=n))
  else:s.add([z.Or(x<100*i,x>=100*i+100) for i in range(n)])
  return sat(s.check())
 if job in ['inject','blocks']:
  # mandatory applications inject into n slots; or n independent such groups of size 6
  def pigeon(k,b):
   v=lambda i,j: b+i*k+j+1
   return [[v(i,j) for j in range(k)] for i in range(k+1)]+[[-v(i,j),-v(h,j)] for i in range(k+1) for h in range(i) for j in range(k)]
  if m=='count':return False # pigeonhole bound: independent of n variables
  k=n if job=='inject' else 6; groups=1 if job=='inject' else n
  if m in ['cadical','split','cores']:
   from pysat.solvers import Cadical195
   with Cadical195() as s:
    for g in range(groups):
     base=g*(k*(k+1)+1);gate=base+k*(k+1)+1
     s.append_formula([row+([-gate] if m=='cores' else []) for row in pigeon(k,base)])
     if m=='split' and not s.solve():return False
     if m=='cores' and not s.solve(assumptions=[gate]):
      assert s.get_core()==[gate];return False
    return s.solve()
  if m=='clingo':
   import clingo
   s=clingo.Control();s.add('base',[],f'1 {{ put(I,J): J=1..{k} }} :- I=1..{k+1}. :- put(I,J), put(H,J), I<H.');s.ground([('base',[])]);return s.solve().satisfiable
  rows=[c for g in range(groups) for c in pigeon(k,g*k*(k+1))]
  if m=='cvc5':
   import cvc5 as c
   tm=c.TermManager();s=c.Solver(tm);s.setLogic('QF_UF');x=[tm.mkConst(tm.getBooleanSort(),str(i)) for i in range(k*(k+1)+1)]
   for row in rows:s.assertFormula(tm.mkTerm(c.Kind.OR,*[x[i] if i>0 else x[-i].notTerm() for i in row]))
   r=s.checkSat();return None if r.isUnknown() else r.isSat()
  import z3 as z
  s=z.Solver();x=z.BoolVector('x',groups*k*(k+1)+1);s.add([z.Or([x[i] if i>0 else z.Not(x[-i]) for i in row]) for row in rows]);return sat(s.check())
 if job=='equality': # two versions agreeing on n switches, model count == 2^n
  from dd.cudd import BDD
  b=BDD(memory_estimate=250000000);b.configure(reordering=False)
  pairs=[('x'+str(i),'y'+str(i)) for i in range(n)]
  b.declare(*(sum(map(list,pairs if m=='zipped' else zip(*pairs)),[])))
  f=b.true
  for x,y in pairs:f&=b.apply('equiv',b.var(x),b.var(y))
  return b.count(f,nvars=n*2)==2**n
 raise ValueError((job,m))

def sat(x):return {'sat':True,'unsat':False,'unknown':None}[str(x)]
def inv(x):return {'sat':False,'unsat':True,'unknown':None}[str(x)]

def lean(m,n):
 # proof of monotonicity for a chain / ground sum of charges. No native_decide.
 if m in ('omega','simp','bv_decide'):
  if m=='bv_decide':
   t='BitVec 8';op='≤'
  else:t='Nat';op='≤' if m=='omega' else '='
  th='example ('+' '.join('x%d'%i for i in range(n+1))+' : '+t+') '+ ' '.join(f'(h{i} : x{i} {op} x{i+1})' for i in range(n))+f' : x0 {op} x{n} := by '+('simp [*]' if m=='simp' else m)
 else:
  th='''def acc : List Nat → Nat
| [] => 0
| n::ns => n + acc ns
def valid (a : List Nat) (k : Nat) := acc a == k
theorem checked (a : List Nat) (k : Nat) (h : valid a k = true) : acc a = k := by simpa [valid] using h
'''+ 'def a := ['+','.join(str(i) for i in range(n))+']\nexample : acc a = '+str(n*(n-1)//2)+' := '+{'kernel':'rfl','decide':'by decide +kernel','reflect':'checked _ _ rfl'}[m]
 return 'import Std\nset_option maxRecDepth 8192\nset_option maxHeartbeats 1000000\n'+th+'\n'

def probe(key):
 job,m,n,src=key
 if job=='proof':
  cmd=['release/bin/lean','-j1','--stdin'];stdin=lean(m,n);limit=6
 else:cmd=[sys.executable,'bench.py',job,m,str(n),src];stdin='';limit=3
 def budget():
  R.setrlimit(R.RLIMIT_CPU,(limit,limit+1));R.setrlimit(R.RLIMIT_CORE,(0,0))
  if job!='proof':R.setrlimit(R.RLIMIT_AS,(1100<<20,1100<<20))
 with S.Popen(cmd,stdin=S.PIPE,stdout=S.PIPE,stderr=S.STDOUT,text=True,preexec_fn=budget) as p:
  p.stdin.write(stdin);p.stdin.close();out=p.stdout.read();pid,status,usage=os.wait4(p.pid,0);p.returncode=os.waitstatus_to_exitcode(status)
  rc=p.returncode; ans='timeout' if rc in [-24,-9] else 'memory' if ('MemoryError' in out or 'out of memory' in out) else 'limit/error' if rc else 'proved' if job=='proof' else out.strip()
  return dict(task=job,method=m,n=n,source=src,result=ans,rc=rc,cpu=round(usage.ru_utime+usage.ru_stime,5),rss_kb=usage.ru_maxrss,detail=out[:140] if rc else '')
def matrix():
 for task,methods,nn in [('duplicate','set pairs z3 cvc5',[2,100,2000,20000,100000]),('cycle','kahn scc idl z3 asp',[2,100,1000,10000,100000]),('gap','sweep scan asp z3 exists div',[1,20,200,2000,20000]),('inject','count cadical z3 cvc5 clingo',[3,7,9,10,12,16]),('blocks','cadical z3 split cores',[1,100,1000,5000]),('equality','blocked zipped',[2,10,16,20,24,100,500]),('proof','decide omega simp bv_decide kernel reflect',[1,10,50,150,500,2000])]:
  for n in nn:
   for m in methods.split():yield task,m,n,'gen'
 for r in json.load(open('sizes.json')):
  for task,methods,seq in [('cycle','kahn scc idl z3 asp',r['rows']),('duplicate','set pairs z3 cvc5',len(r['numbers']))]:
   if seq<2:continue
   for n in ([2,50,500,seq] if r['cc'] in ['pt','br'] else [seq]):
    if n<=seq:
     for m in methods.split():yield task,m,n,r['cc']
if __name__=='__main__':
 if len(sys.argv)>2:
  job,m,n,src=sys.argv[1:];print(json.dumps(do(job,m,int(n),src)))
 else:
  f=Path('curves.jsonl');seen={(r['task'],r['method'],r['n'],r['source']) for r in map(json.loads,f.open())} if f.exists() else set()
  for key in matrix():
   if key in seen:continue
   while os.getloadavg()[0]>=88: time.sleep(15)
   d=probe(key)
   with f.open('a') as w:w.write(json.dumps(d)+'\n')
   seen.add(key)
