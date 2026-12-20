"""Source-linked IR. A Var is local to one version of one instrument.
Expr = atom ID (string), boolean, or tuple (connective, *Expr).
"""
import itertools, re, json, hashlib, datetime, operator
from collections import defaultdict,Counter
from dataclasses import dataclass,asdict,field
OPS={'=':operator.eq,'<':operator.lt,'<=':operator.le,'>':operator.gt,'>=':operator.ge}
def norm(s):return ' '.join(s.lower().split())
def AND(*xs):return True if not xs else xs[0] if len(xs)==1 else ('and',*xs)
def OR(*xs):return False if not xs else xs[0] if len(xs)==1 else ('or',*xs)
def NOT(x):return ('not',x)
def IFF(x,y):return ('iff',x,y)
def leaves(e):
 if type(e)==str:yield e
 elif type(e)!=bool:
  for x in e[1:]:yield from leaves(x)

def digest(x):return hashlib.sha256(x.encode()).hexdigest()
@dataclass(frozen=True)
class Span:
 clause:str
 start:int
 end:int
 words:str
 def label(self):return f'{self.clause}[{self.start}:{self.end}]'

@dataclass(frozen=True)
class Var:
 subject:str
 measure:str
 unit:str='bool'
 when:str='case-day'
 frame:str='text'
 def key(self):return json.dumps([self.subject,self.measure,self.unit,self.when,self.frame],ensure_ascii=False,separators=(',',':'))

@dataclass(frozen=True)
class Linear:
 # Right-hand side = constant + sum(k*x).
 terms:tuple
 constant:int=0
 def run(self,env):return self.constant+sum(k*env[x] for k,x in self.terms)

def variables(a):
 if a.var:yield a.var
 if isinstance(a.value,Var):yield a.value
 if isinstance(a.value,Linear):
  for k,x in a.value.terms:yield x

@dataclass
class Atom:
 source:Span
 kind:str
 var:Var|None=None
 op:str='='
 value:int|bool|Var|Linear=True
 issue:str=''

@dataclass
class Rule:
 id:str
 source:Span
 subject:str
 action:str
 mode:str # must/may/must-not/field/condition/exception/definition/alias
 guard:object
 effect:object=True
 place:str='instrument'
 when:str='case-day'
 links:list=field(default_factory=list) # [kind, rule id, Span]
 unless:object=False
 open:list=field(default_factory=list)
 frame:str='text'
 def group(self):return self.frame,self.subject,self.place,self.when,self.action

class Program:
 def __init__(self,a):
  self.meta={k:v for k,v in a.items() if k!='pp'}
  self.text={p['prov_id']:p['text'] for p in a['pp']}
  assert len(self.text)==len(a['pp'])
  self.scopes={p['prov_id']:{k:p.get(k) for k in ['seq','label_raw','in_force_from','in_force_to']} for p in a['pp']}
  self.rules={};self.atoms={};self.order={};self.bg=[];self.defined=defaultdict(list);self.drop=Counter();self.unknowns=[]
 def span(self,c,i=0,j=None):
  t=self.text[c];w=t[i:j];b=len(t[:i].encode());return Span(c,b,b+len(w.encode()),w)
 def atom(self,s,k,v=None,o='=',n=True,issue=''):
  i=f'a{len(self.atoms)}';self.atoms[i]=Atom(s,k,v,o,n,issue);return i
 def unknown(self,s,why):
  i=self.atom(s,'UNKNOWN',issue=why);self.unknowns.append(i);return i
 def add(self,r):
  assert r.id not in self.rules;self.order[r.id]=len(self.rules); self.rules[r.id]=r;return r
 def export(self):return dict(meta=self.meta,clauses={k:dict(v,sha256=digest(self.text[k])) for k,v in self.scopes.items()},rules=self.rules,atoms=self.atoms,background=self.bg,dropped=self.drop,blocked=sorted(getattr(self,'blocked',())))
 def vars(self,f):return {v for i in leaves(f) for v in variables(self.atoms[i])}
 def finalize(self):
  # Only explicit equivalences are background; never permissions, nor effects of a duty.
  domain={}
  for i,a in self.atoms.items():
   for v in variables(a):
    if v.unit!='bool' and v not in domain:domain[v]=a.source
  for v,s in domain.items():
   day=v.unit=='ordinal-day';lo=1 if day or v.unit=='weekday' else 0
   if v.unit=='relative day':continue  # signed offset from receipt
   code=self.atom(s,'domain',v,'>=',lo)
   self.bg.append((s.label()+' domain',code,[]))
   if v.unit=='weekday':self.bg.append((s.label()+' week',self.atom(s,'domain',v,'<=',7),[]))
   if day:self.bg.append((s.label()+' calendar',self.atom(s,'domain',v,'<=',datetime.date.max.toordinal()),[]))
  for r in self.rules.values():
   if r.mode in ('definition','alias'):
    self.defined[self.atoms[r.effect].var].append(r)
    self.bg.append((r.source.label(),IFF(r.effect,r.guard),r.open))
  # Repeated, circular or ambiguous definitions cannot certify any reading.
  graph={v:set().union(*(self.vars(r.guard) for r in rs))&self.defined.keys() for v,rs in self.defined.items()}
  for v,rs in self.defined.items():
   todo=list(graph[v]);seen=set()
   while todo:
    w=todo.pop()
    if w not in seen:seen.add(w);todo.extend(graph[w])
   if len(rs)>1 or v in seen:
    for r in rs:r.open.append(self.unknown(r.source,'term has several or recursive frames'))
  return self
 def metrics(self):
  rs=list(self.rules.values());return dict(provisions=len(self.text),represented=len({r.source.clause for r in rs}),rules=len(rs),unknown_atoms=len(self.unknowns),atoms=sum(a.kind!='domain' for a in self.atoms.values()),closed=sum(not r.open for r in rs))

def evaluate(p,f,env):
 if isinstance(f,bool):return f
 if isinstance(f,str):
  a=p.atoms[f];return OPS[a.op](env[a.var],env[a.value] if isinstance(a.value,Var) else a.value.run(env) if isinstance(a.value,Linear) else a.value)
 xs=[evaluate(p,e,env) for e in f[1:]]
 if f[0]=='not':return not xs[0]
 if f[0]=='iff':return xs[0]==xs[1]
 return (all if f[0]=='and' else any)(xs)

def dump(obj,**kwargs):return json.dumps(obj,ensure_ascii=False,default=lambda v:asdict(v) if hasattr(v,'__dataclass_fields__') else str(v),**kwargs)
