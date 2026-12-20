import z3 as z, re,json,hashlib
from z3.z3util import get_vars
from pathlib import Path as P
assert z.get_version_string()=='4.15.4'
def parts(a):return sum(map(parts,a.children()),[]) if z.is_and(a) else [a]
def constants(a):
 if z.is_int_value(a)or z.is_rational_value(a):return [a]
 return sum(map(constants,a.children()),[])
def inspect(p):
 raw=p.read_text();decl='\n'.join(re.findall(r'^\(declare.*$',raw,re.M));file=p.with_suffix('.out');answers=re.findall('^(sat|unsat|unknown)$',file.read_text(),re.M)if file.exists() else []
 for i,m in enumerate(re.finditer(r'^\(assert [\s\S]*?(?=\n\(check-sat)',raw,re.M)):
  label=raw[:m.start()].split(';')[-1].split('\n')[0].strip()[:100];f=z.parse_smt2_string(decl+'\n'+m[0])[0];args=parts(f);variables=get_vars(f);s=z.Solver();s.set(timeout=1000);r=str(s.check(f));names=[z.Bool('row_'+str(k)) for k in range(len(args))];s.add([z.Implies(fl,expr)for fl,expr in zip(names,args)]);s.check(*names);core=list(map(str,s.unsat_core()))
  replay=None
  if r=='sat':
   model=s.model();replay=z.is_true(model.eval(f,model_completion=True));w={str(x):str(model.eval(x,model_completion=True)) for x in variables}
  facts=[k for k,v in enumerate(args) if z.is_eq(v) and len(get_vars(v))==1 and constants(v)]
  bindings={str(x)for k in facts for x in get_vars(args[k])};other=[fl for k,fl in enumerate(names) if k not in facts]
  free={str(x)for x in variables}-bindings
  bg=str(s.check(*(names[k]for k in facts)));alone=str(s.check(*other));drops=[str(s.check(*(names[:j]+names[j+1:])))for j in range(len(names))]
  nums={n.sexpr():n for n in constants(f)};e=z.substitute(f,*[(v,z.Const('n'+str(j),v.sort()))for j,v in enumerate(nums.values())]);erased=str(s.check(e))
  yield dict(file=str(p),sha=hashlib.sha256(p.read_bytes()).hexdigest(),line=raw.count('\n',0,m.start())+1,label=label,formula=m[0],i=i,output=answers[i] if i<len(answers)else None,r=r,box=bg,goal=alone,core=core,erased=erased,drops=drops,free=sorted(free),facts=facts,orders=len(re.findall(r'\([<>]=? ',m[0])),w=w if r=='sat'else None,replay=replay)
with open('proofs/register/smt.jsonl','w')as out:
 for p in sorted(P('formal-wave/wlform-z3/ev').glob('*.smt2')):
  for a in inspect(p):print(json.dumps(a),file=out)
