# Parse the output, do not import the generator. Keep a countermodel for each affected index.
import re,json,gzip,hashlib,operator,z3 as z,subprocess,os
from pathlib import Path as P
r=P('proofs/register');p=P('compose/cert');src=(p/'Batch.lean').read_text();rows=[*map(json.loads,gzip.open(p/'claims.gz'))];H=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();print(H(p/'Batch.lean'),H(p/'claims.gz'),flush=True)
assert src==(p.parent/'Compose.lean').read_text()+(p/'check.leanpart').read_text()
lines=[x.strip().rstrip('],')for x in src.splitlines() if x.lstrip().startswith('(.both ')]
def parse(s):
 ts=re.findall(r'\(|\)|[.a-z]+|-?\d+',s)[::-1]
 def read():
  if ts[-1]!='(':return ts.pop()[1:] if ts[-1].startswith('.') else int(ts.pop())
  ts.pop();a=[]
  if ts[-1].startswith('.'):a=[ts.pop()[1:]]
  while ts[-1]!=')':a.append(read())
  ts.pop();return a[0] if len(a)==1 else a
 v=read();assert not ts;return v
def V(i,b):return (z.Bool if b else z.Int)('v'+str(i))
def expr(t):
 k,*a=t
 if k in ['flag','var']:return V(a[0],k=='flag')
 if k=='lit':return a[0]
 if k=='always':return True
 return dict(means=operator.eq,le=operator.le,lt=operator.lt,both=z.And,unless=lambda a,b:z.And(a,z.Not(b)))[k](*(expr(x)if isinstance(x,list)else True for x in a))
def form(t):
 if type(t)==str:return '.'+t
 if type(t)==int:return str(t)
 return '(.'+t[0]+' '+' '.join(map(form,t[1:]))+')'
def check(t,k):
 s=z.Solver();s.set(timeout=500);s.add(t);a=str(s.check());assert a==k,a
 return str(s.model())if a=='sat'else None
def flat(x):return flat(x[1])+flat(x[2])if x[0]=='both'else [x]
def matching(row):
 atoms=row['atoms'];vs=row['vars'];assert all(isinstance(x,dict)for x in vs)
 def g(t):
  if type(t)==str:
   a=atoms[t];v=a['var'];x=V(vs.index(v),v['unit']=='bool');return {'=':operator.eq,'<=':operator.le,'>=':operator.ge,'<':operator.lt}[a['op']](x,a['value'])
  return {'iff':operator.eq,'and':z.And,'not':z.Not,'or':z.Or}[t[0]](*map(g,t[1:]))
 return [g(t)for k,t in row['formulas']]
parsed=[parse(x)for x in lines];print(len(lines));out=[];mutants=[]
for i,t in enumerate(parsed):
 orig=expr(t);check(orig,'unsat');n=flat(t);ok=False
 for j in range(len(n)):
  m=n[:j]+n[j+1:];mt=m[0]
  for a in m[1:]:mt=['both',mt,a]
  try:model=check(expr(mt),'sat')
  except AssertionError:continue
  mutants.append(form(mt));out.append([i,j,model]);ok=True;break
 assert ok
for a in rows:
 t=parsed[a['index']];q=matching(a);parts=[]
 while len(parts)+1<len(q):assert t[0]=='both';parts.insert(0,expr(t[2]));t=t[1]
 parts.insert(0,expr(t));check(z.Or(*[x!=y for x,y in zip(parts,q)]),'unsat')
print('per label equivalent',len(rows),'twins',len(out),flush=True);(r/'twins.json').write_text(json.dumps(out))
# In one compilation, require the whole kernel batch and separately reject each omission.
tmp=r/'TryBatch.lean';test=src.replace('end Compose\n', 'end Compose\n',1);i=test.rindex('end Compose');test=test[:i]+'\n'.join('example : check '+x+' = false := by decide +kernel'for x in mutants)+'\nend Compose\n';tmp.write_text(test)
try:
 a=subprocess.run([os.path.expanduser('~/.elan/bin/lean'),'+leanprover/lean4:v4.35.0','-j1',str(tmp)],capture_output=True,text=True,timeout=120);print(a.returncode,(a.stdout+a.stderr)[:650]);assert a.returncode==0
finally:tmp.unlink()
