import itertools as it
from pathlib import Path as P
import sys,os,json,re,hashlib,collections,inspect
import z3 as z
from z3.z3util import get_vars
assert z.get_version_string()=='4.15.4'
out=P('proofs/register').resolve();os.chdir('formal');sys.path.insert(0,os.getcwd());import single
from bridge import controls
R=z.Solver;F=z.SolverFor;exec(inspect.getsource(single.smt).replace('def smt','def instrument').replace('  s.add(f);','  flags.append(negative);s.add(f);'))
class Inspector:
 def __init__(self,*a): self.rows=[]
 def add(self,f):self.rows.append(f)
 def check(self):
  f=z.And(*self.rows);st=f.sexpr();args=[]
  def parts(c):
   if z.is_and(c):
    for g in c.children():parts(g)
   else:args.append(c)
  parts(f);s=R();s.set(timeout=1000);r=s.check(f);v=get_vars(f);w={str(x):str(s.model().eval(x,model_completion=True)) for x in v}if r==z.sat else None
  b=[z.Bool('row_'+str(i)) for i in range(len(args))];s.add(*[z.Implies(k,p) for k,p in zip(b,args)])
  s.check(*b);core=list(map(str,s.unsat_core()));drops=[str(s.check(*(b[:i]+b[i+1:]))) for i in range(len(b))]if len(b)<100 else None
  atoms=[]
  def replace(c):
   if z.is_int_value(c):
    atoms.append(c);return z.Int('slot_'+str(len(atoms)))
   if not c.num_args():return c
   return c.decl()(*map(replace,c.children()))
  try:e=replace(f);erased=[str(s.check(e)),str(s.check(z.Not(e)))]
  except Exception:erased=None
  logs.append(dict(smt=st,orders=len(re.findall(r'\([<>]=? ',st)),products=st.count('(* '),polarity='unsat'if flags[-1]else'sat',status=str(r),search=[str(x)for x in v],w=w,core=core,drops=drops,erased=erased,slots=len(atoms),goal_only=str(s.check(args[-1]))if args else None,opposite=str(s.check(z.Not(f)))))
  return r
race=collections.defaultdict(dict)
for d in map(json.loads,open('race/deck.jsonl')):race[d['method']].update(zip(d['ids'],d['ans']))
print({k:(len(d),list(d.values()).count(None),sum(d[i]!=race['Python'][i] for i in d))for k,d in race.items()})
with open(out/'method.jsonl','w')as g:
 for i,(k,rows) in list(json.load(open('race/deck.json')).items())+[(k+str(j),(k,row))for k,t in single.T.items()if t['op'] not in single.external for j,row in enumerate(controls(k))]:
  op=single.T[k]['op'];logs=[];flags=[];d=dict(id=i,typ=k,rows=rows,op=op,stored=race['Z3'].get(i),attacks=logs)
  if op not in single.external:
   try:
    arg=single.typecheck(op,rows);z.Solver=z.SolverFor=Inspector
    d['answer']=instrument(op,arg);d['python']=single.script(op,arg);assert d['answer']==d['python'];assert i not in race['Z3']or d['answer']==d['stored']
   except Exception as e:d['err']=repr(e)
   finally:z.Solver=R;z.SolverFor=F
  print(json.dumps(d),file=g)
print(collections.Counter(d.get('err','ok')for d in map(json.loads,open(out/'method.jsonl'))).most_common(6))
with open(out/'detect.jsonl','w')as g:
 for p in P('../detect/bench').glob('Check_*.lean'):
  for i,(j,x,y,b) in enumerate(re.findall(r'example : check (\d) (\d+) (\d+) = (true|false)',p.read_text())):
   j,x,y=map(int,(j,x,y));a,c=z.Ints('a b');f=[a==x,c==y,[a==c,a!=c,z.And(a>=1,a<=c),a>=c][j]];s=R();s.set(timeout=1000);bg=str(s.check(*f[:2]));ans=str(s.check(*f));core=list(map(str,s.unsat_core()));drops=[str(s.check(*[e for l,e in enumerate(f) if k!=l]))for k in range(3)];erased=str(s.check(f[-1]));truth=[x!=y,x==y,not 1<=x<=y,x<y][j];assert truth==(b=='true')==(ans=='unsat')
   print(json.dumps(dict(id=p.stem+':'+str(i),op=['same','unique','bounded','future'][j],x=x,y=y,b=truth,box=bg,answer=ans,core=core,erased=erased,drops=drops)),file=g)
