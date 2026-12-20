# Full occurrence-level stress test. NOT a source clause deletion.
from lift import second,z,base,P,json,sys,collections
import re,os,time,gzip
from z3.z3util import get_vars
D=base.resolve();orig=z.Solver;C=collections.Counter;label=C();start=time.process_time()
def rows(f):return map(json.loads,open(D/(f+'.jsonl')))
def metrics(f):
 m={};counts=C()
 def visit(v):
  k=v.get_id()
  if k in m:return m[k]
  vs=[visit(x)for x in v.children()];flag=any(vs)or(z.is_const(v)and v.decl().kind()==z.Z3_OP_UNINTERPRETED);m[k]=flag
  if z.is_mul(v)and sum(vs)>=2:counts['products']+=1
  if z.is_app(v)and v.decl().kind() in [z.Z3_OP_GE,z.Z3_OP_GT,z.Z3_OP_LE,z.Z3_OP_LT]:counts['orders']+=1
  return flag
 visit(f);return dict(orders=counts['orders'],products=counts['products'],chars=len(f.sexpr()))
def run(key,f,result,sub=0):
 # cvc5 does not take Z3's custom pseudo-boolean syntax; rewrite 2-or-more as count.
 def normal(e):
  if (z.is_add(e)or z.is_mul(e))and e.num_args()==1:return normal(e.arg(0))
  if z.is_quantifier(e):return e
  if e.decl().kind()==z.Z3_OP_PB_AT_LEAST:return z.Sum([z.If(x,1,0)for x in e.children()])>=e.decl().params()[0]
  if not e.num_args():return e
  return e.decl()(*map(normal,e.children()))
 facts=[]
 def loosen(e):
  if z.is_quantifier(e):
   assert e.is_exists()and e.num_vars()==1;u=z.Const("opened_binding",e.var_sort(0));return z.Exists([u],loosen(z.substitute_vars(e.body(),u)))
  if z.is_true(e)or z.is_false(e)or z.is_int_value(e)or z.is_rational_value(e):
   v=z.Const('slot_'+str(len(facts)),e.sort());facts.append(v==e);return v
  if not e.num_args():return e
  return e.decl()(*map(loosen,e.children()))
 h=loosen(f);g=normal(f);s=orig();s.set(timeout=1000);tags=[z.Bool('bound'+str(i))for i in range(len(facts))];s.add([z.Implies(a,b) for a,b in zip(tags,facts)])
 def ask(*fs):return str(s.check(*fs))
 begin=time.perf_counter_ns();actual=ask(f);ms=(time.perf_counter_ns()-begin)/1e6
 assert result==actual,(key,f,result,actual)
 assert ask(f!=g)=='unsat' and ask(f!=h,*tags)=='unsat',(key,h)
 c=second(g,z.BoolVal(True));assert c==result,(key,c)
 er=[ask(t)for t in [h,z.Not(h)]];assert ask(h,*tags)==result
 core=[str(n)for n in s.unsat_core()if str(n).startswith('bound')] if result=='unsat'else []
 drop=[ask(h,*tags[:i],*tags[i+1:])for i in range(len(tags))];family=key.split(':')[0];label[family,result,*er]+=1
 d=dict(id=key,sub=sub,status=result,second=c,core=core,erased=er,slots=list(map(str,facts)),drop=drop,metrics=metrics(f),ms=ms)
 print(json.dumps(d),file=out)
def replay_inputs(run):
 for file in ['smt','additional']:
  for d in rows(file):
   p=P(d['file']);raw=p.read_text();dec='\n'.join(re.findall(r'^\(declare.*$',raw,re.M))if file=='smt'else raw.split('(push)')[0] if '(push)'in raw else ''
   f=z.And(*z.parse_smt2_string(dec+'\n'+d['formula']));key=d.get('family','first:'+p.stem)+':'+p.stem+':'+str(d['i']);run(key,f,d['r'])
 for d in rows('extra-waves'):
  text=d['formula'];names=set(re.findall(r'\b(?:p__\d+|n|x)\b',text));vard={k:z.Real(k)if k=='x'else z.Int(k)for k in names};f=z.parse_smt2_string('(assert '+text+')',decls=vard)[0];run(d['family']+':'+d['id'],f,d['r'])
 for d in rows('detect'):
  a,b=z.Ints('a b');f=z.And(a==d['x'],b==d['y'],{'same':a==b,'unique':a!=b,'bounded':z.And(1<=a,a<=b),'future':a>=b}[d['op']]);run('detect:'+d['id'],f,d['answer'])
 os.chdir('formal');sys.path.insert(0,os.getcwd());import single
 class Probe:
  def __init__(self,*v):self.args=[]
  def add(self,f):self.args.append(f)
  def check(self):
   f=z.And(*self.args);formulas.append(f);s=orig();s.add(f);return s.check()
 for d in rows('method'):
  if not d['attacks']:continue
  old=z.SolverFor;formulas=[]
  try:
   z.Solver=z.SolverFor=Probe;assert single.smt(d['op'],single.typecheck(d['op'],d['rows']))==d['answer']
  finally:z.Solver=orig;z.SolverFor=old
  for i,(f,q) in enumerate(zip(formulas,d['attacks'],strict=True)):
   assert f.sexpr()==q['smt'];run('single:'+d['id'],f,q['status'],i)
if __name__=='__main__':
 out=gzip.open(D/'double.gz','wt')
 replay_inputs(run)
 out.close();print(sum(label.values()),round(time.process_time()-start,3),label)
