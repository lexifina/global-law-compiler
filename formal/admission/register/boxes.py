from formal.solver import solve,compile_rules,z
from formal.replay import point
import gzip,json,collections,time,hashlib,re,copy,traceback
from pathlib import Path as P
base=P('proofs/register'); x=z.Int('case');seen={}
def test(q):
 t=q['template'];r=q['rules'];lo,hi=q['domain']; k='eligible' if t=='impossible' else 'hit'
 p=compile_rules(t,r,x)[k];form=p.sexpr();b=z.And(x>=lo,x<=hi)
 s=z.Solver();s.set(timeout=1000)
 def ask(*args):return str(s.check(*args))
 st=time.process_time_ns();bg=ask(b);goal=ask(p);both=ask(b,p);tm=(time.process_time_ns()-st)/1e6
 w=s.model().eval(x,model_completion=True).as_long() if both=='sat' else None
 a=dict(box=bg,goal=goal,both=both,example=w,replay=w is None or bool(point(t,r,w)[k]),opposite=ask(b,z.Not(p)),ms=tm,
        length=len(form),orders=len(re.findall(r'\((?:<=?|>=?) ',form)),hash=hashlib.sha256(form.encode()).hexdigest(),
        direction='unsat' if t=='impossible' else 'sat',core=[],assumptions={},erased=None,drops={},with_example=ask(b,p,x==(w if w is not None else lo)))
 a['trivial']=False
 if t in ('countries','limits'):
  a['trivial']=r['mode'] in ('either','both','a_only','b_only') and all(len(r[i])==1 and r[i][0][0]==r[i][0][1]for i in 'ab')
 if t=='impossible':a['trivial']=len(r['rows'])==2 and all(l==h for l,h in r['rows'])
 # Group endpoints by locked row (not a claim to know the source clause). Replace each by its own fresh variable.
 facts={};shape=[]
 def abstract(obj,path):
  if type(obj)==dict:return {i:abstract(v,path+'_'+i) for i,v in obj.items()}
  if type(obj)==list:
   if len(obj)==2 and all(type(i)==int for i in obj) and not path.endswith('rank'):
    u,v=z.Ints('lo'+path+' hi'+path);facts[path]=z.And(u==obj[0],v==obj[1]);shape.append(u<=v);return [u,v]
   return [abstract(v,path+'_'+str(i)) for i,v in enumerate(obj)]
  return obj
 if t=='clocks':
  ar=copy.deepcopy(r)
  # day floor in compiler uses //, so keep starts fixed
  for i in 'ab':
   for j in ('amount','excluded_hours'):
    path=i+'_'+j;v=z.Int(path);facts[path]=v==r[i][j];shape.append(v>=0);ar[i][j]=v
 else: ar=abstract(r,'rule')
 e=compile_rules(t,ar,x)[k];a['assumptions']={i:str(v) for i,v in facts.items()}
 # assumptions tracked individually, fixed domain and structural choices retained
 sol=z.Solver();sol.set(timeout=1000);names=['domain','query']+list(facts);flags=list(map(z.Bool,names));sol.add(*shape)
 for flag,term in zip(flags,[b,e]+list(facts.values())):sol.add(z.Implies(flag,term))
 a['rebound']=str(sol.check(*flags));a['core']=[str(f)for f in sol.unsat_core()];a['erased']=str(sol.check(*flags[:2]));a['erased_opposite']=ask(b,z.Not(e),*shape)
 for i in range(2,len(names)):a['drops'][names[i]]=str(sol.check(*(flags[:i]+flags[i+1:])))
 return a
cache={r['receipt']:r for r in map(json.loads,gzip.open(base/'boxes.gz'))} if (base/'boxes.gz').exists() else {}
with gzip.open(base/'next.gz','wt') as out:
 for i,line in enumerate(gzip.open(base/'records.gz')):
  ps,r=json.loads(line);q=r['question'];t=q['template'];key=json.dumps([t,q['domain'],q['rules']],sort_keys=True)
  if r['receipt'] in cache:
   print(json.dumps(dict(cache[r['receipt']],paths=ps)),file=out);continue
  a=dict(receipt=r['receipt'],paths=ps,template=t)
  try:
   if key not in seen:seen[key]=test(q)
   a.update(seen[key],cached=seen[key].get('used',False));seen[key]['used']=True
   o=solve(r);a.update(status=o['status'],twin=o.get('twin_caught'),review=o['review'],calls=o['queries'],full_ms=o['ms'],global_hit=o.get('original',{}).get('global_hit'))
  except Exception as e:
   a['exception']=str(e)
   if i<5:traceback.print_exc()
  print(json.dumps(a),file=out)
  if i%250==0: print(i,len(seen),str(a.get('exception','OK'))[:90],flush=True);out.flush()

(base/'next.gz').replace(base/'boxes.gz')
