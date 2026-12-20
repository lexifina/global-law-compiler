from isolate import pending
from compose import *
import z3,time

def cvc_check(p,fs):
 import cvc5 as c
 tm=c.TermManager(); s=c.Solver(tm); s.setOption('tlimit-per','600');s.setLogic('QF_LIA');k=c.Kind
 vals={};cmp={'=':k.EQUAL,'<':k.LT,'>':k.GT,'<=':k.LEQ,'>=':k.GEQ};op={'and':k.AND,'or':k.OR,'not':k.NOT,'iff':k.EQUAL}
 def term(f):
  if type(f)==bool:return tm.mkBoolean(f)
  if type(f)!=str:return tm.mkTerm(op[f[0]],*(term(t) for t in f[1:]))
  a=p.atoms[f];v=a.var;assert v
  for x in variables(a):
   if isinstance(x,Var) and x not in vals:vals[x]=tm.mkConst(tm.getBooleanSort() if x.unit=='bool' else tm.getIntegerSort(),f'x{len(vals)}')
  n=None if isinstance(a.value,Linear) else vals[a.value] if isinstance(a.value,Var) else tm.mkBoolean(a.value) if v.unit=='bool' else tm.mkInteger(a.value)
  if isinstance(a.value,Linear):
   n=tm.mkInteger(a.value.constant)
   for w,x in a.value.terms:n=tm.mkTerm(k.ADD,n,tm.mkTerm(k.MULT,tm.mkInteger(w),vals[x]))
  return tm.mkTerm(cmp[a.op],vals[v],n)
 for f in fs:s.assertFormula(term(f))
 return str(s.checkSat())

def story(env):
 groups=defaultdict(list)
 for v,n in sorted(env.items(),key=lambda t:t[0].key()):
  if v.unit=='ordinal-day':n=datetime.date.fromordinal(n).isoformat();t=f'{v.measure}: {n}'
  elif v.unit=='2n exact; 2n+1 interior':t=(f'age: exactly {n//2}' if n%2==0 else f'age: strictly between {n//2} and {1+n//2}')
  elif v.unit=='bool':t=('' if n else 'not ')+v.measure
  else:t=f'{v.measure}: {n} {v.unit}'
  groups[(v.subject,v.when)].append(t)
 return '; '.join(f'{who} on {day}: '+', '.join(attrs) for (who,day),attrs in groups.items()) or 'arbitrary case'

class Engine:
 def __init__(self,p):
  self.p=p;self.cache={};self.z={};self.e={};self.proofs=Counter();self.tags={};self.idx=defaultdict(set);self.bv=[]
  for j,(label,f,_) in enumerate(p.bg):
   vs=p.vars(f);self.bv.append(vs)
   for v in vs:self.idx[v].add(j)
  self.all=tuple(range(len(p.bg)));self.background=self.check(self.all,[])
 def expr(self,f):
  if isinstance(f,bool):return z3.BoolVal(f)
  if type(f)!=str:return {'and':z3.And,'or':z3.Or,'not':z3.Not,'iff':operator.eq}[f[0]](*(self.expr(x) for x in f[1:]))
  if f not in self.e:
   a=self.p.atoms[f];v=a.var;assert v
   for x in variables(a):
    if isinstance(x,Var) and x not in self.z:self.z[x]=(z3.Bool if x.unit=='bool' else z3.Int)(f'v{len(self.z)}')
   self.e[f]=OPS[a.op](self.z[v],self.z[a.value] if isinstance(a.value,Var) else a.value.run(self.z) if isinstance(a.value,Linear) else a.value)
  return self.e[f]
 def component(self,q):
  vs=set().union(*(self.p.vars(e) for _,e in q.test+q.controls+q.contrast));pending=list(vs);js=set()
  while pending:
   for j in self.idx[pending.pop()]-js:
    pending.extend(self.bv[j]-vs);vs.update(self.bv[j]);js.add(j)
  return tuple(sorted(js))
 def name(self,k,n):
  name=f'[{n}]{k}';self.tags[name]=k;return z3.Bool(name)
 def check(self,idx,test):
  if idx not in self.cache:
   if len(self.cache)>12:self.cache.clear()
   s=z3.SolverFor('QF_LIA');s.set(timeout=180)
   for j in idx:
    k,f,_=self.p.bg[j];s.assert_and_track(self.expr(f),self.name(k,f'b{j}'))
   self.cache[idx]=s
  s=self.cache[idx];s.push()
  try:
   for j,(k,f) in enumerate(test):s.assert_and_track(self.expr(f),self.name(k,f't{j}'))
   t=time.perf_counter();res=str(s.check());self.proofs[res]+=1;d=dict(result=res,us=round(1e6*(time.perf_counter()-t)))
   if res=='sat':
    m=s.model();fs=[self.p.bg[j][1] for j in idx]+[e for k,e in test];env={}
    for v in set().union(*(self.p.vars(e) for e in fs)):
     x=m.eval(self.z[v],model_completion=True);env[v]=z3.is_true(x) if v.unit=='bool' else x.as_long()
    assert all(evaluate(self.p,e,env) for e in fs)
    d.update(replay=True,story=story(env),values={v.key():n for v,n in env.items()})
   elif res=='unsat':
    tags=[t.decl().name() for t in s.unsat_core()]
    d['core']=[self.tags[t] for t in tags]
    # Do not parse clause identifiers out of labels: e.g. §1 vs §11,
    # and cross-reference labels include the *referring* text too.
    positions=[t[1:t.index(']')] for t in tags]
    d['core_ids']=positions
    fs=[self.p.bg[int(t[1:])][1] if t[0]=='b' else test[int(t[1:])][1] for t in positions]
    d['support']=sorted({self.p.atoms[i].source.clause for f in fs for i in leaves(f) if self.p.atoms[i].kind!='domain'})
   else:d['reason']=s.reason_unknown()
   return d
  finally:s.pop()
 def answer(self,q):
  p=self.p;idx=self.component(q);bg=[p.bg[j] for j in idx];f=q.f
  unresolved=sorted(set(q.issues+[i for k,_,o in bg for i in o]))
  vs=p.vars(f);n=sum(p.atoms[i].var.unit!='bool' for e in [f]+[e for k,e,o in bg] for i in leaves(e))
  rec=dict(question=q,quality=pending(p,q,idx),background_indices=idx,unresolved=unresolved,variables=len(vs),comparisons=n,verdict='UNKNOWN',hit=False,signal=False)
  if unresolved and any(p.rules[r].frame=='schedule' for r in q.rules):rec['reason']='invalid schedule';return rec
  if self.background['result']!='sat':rec['reason']='invalid or undecided act background';return rec
  if max(n,len(vs),len(q.test))>256:rec['reason']='size';return rec
  neg=[('NOT ('+' ; '.join(dict.fromkeys(k for k,e in q.test))+')',NOT(f))]
  todo=[('slice',idx,[]),('positive',idx,q.test),('negative',idx,neg)]
  for i,pair in enumerate(q.contrast):todo.append((f'contrast{i}',idx,[pair]))
  start=len(todo)
  for i,pair in enumerate(q.controls):todo.append((f'live{i}',idx,[pair]))
  for m,label in enumerate(q.remove):todo.append(('without_definition'+str(m),tuple(j for j in idx if p.bg[j][0]!=label),q.test))
  for key,js,test in todo:rec[key]=self.check(js,test)
  if any(rec[key]['result']=='unknown' for key,_,_ in todo):rec['reason']='solver unknown';return rec
  assert rec['slice']['result']=='sat' and 'sat' in (rec['positive']['result'],rec['negative']['result'])
  if any(rec[key]['result']!='sat' for key,_,_ in todo[start:]):rec['reason']='unsupported premise or vacuity';return rec
  if rec['positive']['result']==q.target:
   # A tracked assumption from the test must occur in every unsatisfiable answer.
   assert all(not (rec[key]['result']=='unsat' and not {k for k,_ in test}.intersection(rec[key]['core'])) for key,_,test in todo)
   rec['cvc5']={key:cvc_check(p,[p.bg[j][1] for j in js]+[e for k,e in test]) for key,js,test in todo}
   if any(rec['cvc5'][key]!=rec[key]['result'] for key,_,_ in todo):rec['reason']='second solver';return rec
   clauses={p.rules[i].source.clause for i in q.rules}
   if len(clauses)<2:rec['reason']='single provision';return rec
   if q.target=='unsat':
    positions=rec['positive']['core_ids']
    core=[p.bg[int(t[1:])][1] if t[0]=='b' else q.test[int(t[1:])][1] for t in positions]
    rec['core_recheck']=cvc_check(p,core)
    if rec['core_recheck']!='unsat':rec['reason']='core not confirmed';return rec
    if len(clauses.intersection(rec['positive']['support']))<2:
     rec['reason']='single provision core';return rec
   rec['signal']=True
  if unresolved:rec['reason']='open text or scope';return rec
  rec.update(verdict=rec['positive']['result'],hit=rec['signal']);return rec
