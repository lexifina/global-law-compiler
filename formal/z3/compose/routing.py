"""Fixed theory-tab warnings, untracked SMT graph; not evidence of legal scope."""
from offline import *
import statistics

def source():
 for i,z,d in records():
  p=hydrate(d);e=Engine(p)
  for r in d['questions']:
   q=Ask(**r['question']);f=AND(*[p.bg[j][1]for j in r['background_indices']],q.f)
   yield 'V3',e.expr(f),r['positive']['result']
 for r in [json.load(open('p.test'))]+json.load(open('switch.json')):
  p=r['projection'];c=p['steps']['positive'];smt=p['header']+''.join('(assert '+p['assertions'][k]+')\n'for k in c['terms'])
  yield 'PT',z3.And(list(z3.parse_smt2_string(smt))),c['result']

def graph(e):
 seen={};ct=Counter()
 def walk(e):
  k=e.get_id()
  if k in seen:return seen[k]
  vs=sum(walk(y)for y in e.children());b=vs>0 or z3.is_const(e) and e.decl().kind()==z3.Z3_OP_UNINTERPRETED
  if vs>=2 and z3.is_mul(e):ct['prod']+=1
  if e.decl().kind() in [z3.Z3_OP_LE,z3.Z3_OP_GE,z3.Z3_OP_LT,z3.Z3_OP_GT]:ct['order']+=1
  seen[k]=b;return b
 walk(e);return ct['order'],ct['prod'],len(e.sexpr())

def replay():
 groups=defaultdict(dict)
 for k,e,v in source():
  h=digest(e.sexpr());a=groups[k];t=graph(e)
  if h in a:assert a[h][:2]==(v,t);continue
  s=z3.SolverFor('QF_LIA');s.set(timeout=100);s.add(e);start=time.perf_counter();r=str(s.check());us=round((time.perf_counter()-start)*1e6)
  assert r in [v,'unknown'];a[h]=(v,t,r,us)
  if k=='PT':print(k,h[:8],a[h])
 for k,g in groups.items():
  w=list(g.values());print(k,len(w),'time_us',statistics.median(u for v,t,r,u in w),max(u for v,t,r,u in w))
  for j,cut in enumerate([43,8,8579]):
   print('max',max(t[j]for v,t,r,u in w),'cut',cut,'(warn,unknown)',Counter((t[j]>=cut,r=='unknown')for v,t,r,u in w))
if __name__=='__main__':replay()
