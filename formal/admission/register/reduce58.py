# Audit-only stronger deletion certificates. Execute with proofs/env + formal/env/bin/python -B.
import hashlib,collections as C,time,gzip,json,os,sys
from double import replay_inputs,z,get_vars,D,orig
from lift import lift,x
H=lambda s:hashlib.sha256(s.encode()).hexdigest()
assert __debug__
start=time.process_time(); stats=C.Counter();perf=C.Counter();cases={};rows=[]

def atoms(e):
 if z.is_and(e):return sum((atoms(t) for t in e.children()),[])
 return [e]
def conjunction(es):return z.And(*es)if es else z.BoolVal(True)
def var(e):return z.is_const(e) and e.decl().kind()==z.Z3_OP_UNINTERPRETED
def bind(e):
 if not z.is_eq(e):return False
 a,b=e.children()
 return var(a) and not get_vars(b) or var(b) and not get_vars(a)

def solve(labels,facts,goals,structure,vs,truth,alt=None):
 # Only supplied assertions tracked. Zero truth from the law inferred by this program.
 s=orig();s.set(timeout=1200);s.add(*structure);f=conjunction(facts);g=conjunction(goals);A=z.And
 def ask(*terms):
  r=str(s.check(*terms));assert r in ['sat','unsat'],(r,s.reason_unknown());return r
 def show(vs):
  m=s.model();return {str(t):m.eval(t,model_completion=True).sexpr() for t in vs}
 a=ask(f);base=show(vs) if a=='sat'else None;b=ask(g);off=ask(f,z.Not(g));actual=ask(f,g);assert truth==actual,(truth,actual)
 model=show(vs)if actual=='sat'else None
 single={};move={}
 if a=='sat':
  for v in vs:
   # Find two assignments equal everywhere BUT this coordinate, both respecting facts,
   # then demand that the verdict differ. Separate a movable but irrelevant coordinate.
   w=z.FreshConst(v.sort());sub=lambda e:z.substitute(e,(v,w));c=conjunction(structure)
   stu=[f,sub(f),sub(c),v!=w]
   single[str(v)]=ask(*stu);move[str(v)]=show([*vs,w]) if single[str(v)]=='sat'and ask(*stu,g,z.Not(sub(g)))=='sat' else None
 core=None;minimum={};tracked=facts+goals;idx=list(range(len(tracked)));names=labels
 if actual=='unsat':
  # Deterministic inclusion-minimal subset. Do NOT confuse with least-size or unique core.
  def test(rr):return ask(*(tracked[i]for i in rr))
  for i in range(len(tracked)):
   tmp=[j for j in idx if j!=i]
   if test(tmp)=='unsat':idx=tmp
  assert test(idx)=='unsat';core=[names[i] for i in idx]
  for i in idx:
   assert test([j for j in idx if j!=i])=='sat';mm=s.model();assert z.is_quantifier(tracked[i]) or z.is_false(mm.eval(tracked[i],model_completion=True)),tracked[i]
   minimum[names[i]]=show(sorted(get_vars(A(*facts)),key=str) if labels[0]=="axis_low" else vs)
 prefix=None
 if alt:
  pre=conjunction(alt[:-1]);prefix=[ask(pre),ask(alt[-1]),ask(pre,z.Not(alt[-1]))]
 return dict(base=a,base_model=base,goal=b,negative=off,result=actual,model=model,labels=names,boundary=len(facts),core=core,necessary=minimum,solo=single,flip=move,prefix=prefix)

def hand(key,f,result,sub=0):
 es=atoms(f);ii=[i for i,e in enumerate(es) if bind(e)];jj=[i for i in range(len(es)) if i not in ii];vs=sorted(get_vars(f),key=str)
 r=solve(['c'+str(i) for i in ii+jj],[es[i]for i in ii],[es[i]for i in jj],[],vs,result,es)
 r.update(atoms=[e.sexpr()for e in es],mode='explicit_equalities',key=key,sub=sub);rows.append((key,sub,key+'#'+str(sub)));cases[rows[-1][2]]=r

def summary(mode,r):
 stats[mode,r['result'],r['base'],r['goal'],r['negative']]+=1
 if r['core'] is not None:
  perf[mode,'minSoFar']+=len(r['core']);perf[mode,'core0facts']+=int(not set(r['labels'][:r['boundary']]).intersection(r['core']))
 for k in ['solo','flip']:
  perf[mode,k]+=int(any((t=='sat' if k=='solo' else bool(t))for t in r[k].values()))
 if r['prefix']:perf[mode,'inconsistent_prefix']+=int(r['prefix'][0]=='unsat')

if __name__=='__main__':
 cwd=os.getcwd();replay_inputs(hand);os.chdir(cwd);assert len(rows)==1127==len(cases),len(rows)
 print(len(rows),round(time.process_time()-start,2),flush=True)
 for (ps,r),h in zip(map(json.loads,gzip.open(D/'records.gz')),map(json.loads,gzip.open(D/'lift.gz')),strict=True):
  q=r['question'];tag=H(json.dumps([q['template'],q['domain'],q['rules']],sort_keys=True));key='kit:'+r['receipt'];assert r['receipt']==h['receipt']
  if tag not in cases:
   if len(cases)%200==0:print(len(cases),round(time.process_time()-start,2),flush=True)
   d,st,v,g=lift(q);t=solve(['axis_low','axis_high',*v,'test'],[*d.children(),*v.values()],[g],st,[x],h['fixed']);t.update(mode='lift',key=key,sub=0);cases[tag]=t
  rows.append((key,0,tag));assert cases[tag]['result']==h['fixed']
 assert len(rows)==9893==len(set(rows));print(len(cases),round(time.process_time()-start,2))
 for k,i,tag in rows:summary(cases[tag]['mode'],cases[tag])
 print(stats);print(perf)
 new=D/'minimal58.gz.new';s=json.dumps(dict(keys=rows,cases=cases),separators=(',',':'))
 with gzip.open(new,'wt')as o:o.write(s)
 assert gzip.open(new,'rt').read()==s;new.replace(D/'minimal58.gz')
