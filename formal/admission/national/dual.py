"""Closed-input local runs only. Optimisation by SAT iterations and checked lower bound.
No reads of submitted SMT, no proof emission. Delete and twin labels are diagnostic.
"""
import guard as g, json, gzip
from guard import z,second,require,interpret,Path
class Pair:
 def __init__(self,symbols):
  g.tools();self.x=list(symbols);self.out={};self.checks=0
  require(len(set(map(str,self.x)))==len(self.x),'duplicate')
 def run(self,name,cs,expect=None):
  require(name not in self.out,'duplicate')
  s=z.SolverFor('QF_LIA');s.set(timeout=5000);s.add(*cs)
  smt=g.formula(cs);r=str(s.check());require(r==second.again(smt),'solvers '+name)
  require(expect is None or r==expect,'unexpected '+name+' '+r)
  record=dict(smt=smt,sha256=g.sha(smt),z3=r,cvc5=r);self.out[name]=record
  if r=='sat':
   m=s.model();env={str(x):m.eval(x,model_completion=True).as_long() for x in self.x}
   require(all(interpret(e,env) is True for e in cs),'assignment')
   self.checks+=len(cs);record['model']=env;return env
  require(r=='unsat','status')
 def least(self,cs,metric,lo=0):
  m=self.run('any',cs,'sat');hi=interpret(metric,m);require(type(hi)==int and hi>=lo,'bound')
  while hi>lo:
   mid=(hi+lo)//2
   y=self.run('atMost'+str(mid),[*cs,metric<=mid]);
   if not y:lo=mid+1
   else:hi=interpret(metric,y);require(lo<=hi<=mid,'interval')
  self.run('smaller',[*cs,metric<lo],'unsat')
  return lo,self.run('minimum',[*cs,metric==lo],'sat')
 def deletions(self,hypotheses,fixed):
  # always use this against the strict improvement claim, not mere existence
  return {k:bool(self.run('without:'+k,[*fixed,*[e for j,e in hypotheses.items()if k!=j]])) for k in hypotheses}
 def save(self,filename,**info):
  d=dict(version=g.VERS,runs=self.out,atoms=self.checks,**info)
  print(len(self.out),'paired',sum('model'in a for a in self.out.values()),'models',self.checks,'atoms')
  f=Path(filename+'.new');f.write_bytes(gzip.compress(json.dumps(d,sort_keys=True,ensure_ascii=False).encode(),mtime=0));require(json.load(gzip.open(f))==d,'serialize')
