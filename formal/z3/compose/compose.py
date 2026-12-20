from ir import *
@dataclass
class Ask:
 kind:str
 test:list # conjuncts, each paired with clause/span label
 target:str # sat => existence; unsat => absence
 controls:list # SAT checks (label, expression)
 rules:list
 issues:list
 remove:list=field(default_factory=list) # definitions to switch off (extra feasibility control)
 contrast:list=field(default_factory=list)
 @property
 def f(self):return AND(*(e for k,e in self.test))

def terms(e):return list(e[1:]) if type(e) in (tuple,list) and e[0]=='and' else [e]
def questions(p,cap=512):
 """No precedence by paragraph order: require textual edges. Cycle -> open."""
 groups=defaultdict(list); cache={};count=0
 def plan(r,stack=()):
  if r.id in cache:return cache[r.id]
  label=r.source.label();base=[(label,r.guard)] if r.guard is not True else [];exc=[];pre=[];deps=[r.id];issues=list(r.open)
  if r.unless is not False:exc.append((label+" local unless",NOT(r.unless)))
  for link,t,src in r.links:
   y=p.rules.get(t)
   if not y or y.id in getattr(p,'blocked',set()) or r.group()!=y.group() or y.id in (*stack,r.id) or len(stack)>16:
    issues.append(p.unknown(src,'missing/mismatched or cyclic reference'));continue
   b,x,z,d,o=plan(y,(*stack,r.id));deps+=d;issues+=o
   f=AND(*(e for k,e in b+x+z))
   if link=='requires':base.extend([(src.label()+' requires '+k,term) for k,term in b+x+z])
   elif link=='except':exc.append((src.label()+' '+y.source.label(),NOT(f)))
   elif link=='subject-to':pre.append((src.label()+' '+y.source.label(),NOT(f)))
   else:issues.append(p.unknown(src,'unsupported edge'))
  res=base,exc,pre,deps,issues
  if not stack:cache[r.id]=res
  return res
 def raw(r):return AND(*(f for seq in plan(r)[:3] for k,f in seq))
 def guard(r):return AND(*(raw(field) for field in fields),raw(r))
 def query(kind,test,target,controls,rs,remove=None):
  issues=[];allids=[]
  for r in rs+fields:
   _,_,_,deps,o=plan(r);allids+=deps;issues+=o
  if kind in ['impossible','swallowed','shadow','definition']:
   # Applicability fields restrict the positive guard; no flow from exclusion back into prior.
   test=[(field.source.label()+' field',raw(field)) for field in fields]+test
   controls=[(k,AND(*(raw(field) for field in fields),e)) for k,e in controls]
  test=[(f'{k} /{j}',f) for j,(k,f) in enumerate(test)]
  return Ask(kind,test,target,controls,list(dict.fromkeys(allids)),list(dict.fromkeys(issues)),remove or [])
 for r in p.rules.values():
  if r.frame=="genus" or r.frame.startswith(("immediate:","voyage:","special:","medium:","service:")):continue
  if r.id in getattr(p,'blocked',set()):continue
  if r.mode in ['field','must','may','must-not','application']:groups[r.group()].append(r)
 for key,rs in groups.items():
  body=[r for r in rs if r.mode!='field'];fields=[r for r in rs if r.mode=='field']
  if len(fields)>1:
   p.drop['ambiguous fields']+=1;continue
  for r in body:
   b,x,z,d,o=plan(r);base=AND(*(f for k,f in b));pieces=[(l,e1) for l,e in b for e1 in terms(e)]
   if len({p.rules[t].source.clause for t in d})>=2:
    if len(b)>=2:
     # Each whole linked guard must matter; checking atoms in isolation misses local contradictions.
     deletions=[('without '+k,AND(*(e for l,e in b if l!=k))) for k in dict(b)]
     yield query('impossible',pieces,'unsat',pieces+deletions,[r])
    if x and any(l=='except' for l,j,s in r.links):
     active=AND(base,NOT(r.unless));deletions=[('without '+k,AND(base,*(e for l,e in x if l!=k))) for k,e in x if k!=r.source.label()+' local unless']
     yield query('swallowed',b+x,'unsat',[('positive scope',active),('exception',NOT(AND(*(e for k,e in x))))]+deletions,[r])
    if z:
     deletions=[('without '+k,AND(*(e for l,e in b+x+z if l!=k))) for k,e in z]
     yield query('shadow',b+x+z,'unsat',[('before priority',AND(*(e for k,e in b+x))),('prior',NOT(AND(*(e for k,e in z))))]+deletions,[r])
   defs=[dd for v in sorted(p.vars(base),key=lambda v:v.key()) for dd in p.defined.get(v,[]) if dd.source.clause!=r.source.clause]
   if defs:
    # Test background dependence, not just an unrelated inconsistent proviso.
    yield query('definition',pieces,'unsat',pieces,[r,*defs],[dd.source.label() for dd in defs])
  for field in fields:
   if body and any(r.source.clause!=field.source.clause for r in body):
    yield query('gap',[(field.source.label(),raw(field))]+[(r.source.label(),NOT(raw(r))) for r in body],'sat',[(r.id,AND(guard(field),guard(r))) for r in body],[field,*body])
  if len(body)>48:p.drop['pair overflow']+=len(body)*(len(body)-1)//2;continue
  for s,t in itertools.combinations(body,2):
   if s.source.clause==t.source.clause:continue
   u,v=(s,t) if t.mode=='must-not' else (t,s);a,b=guard(u),guard(v);la,lb=u.source.label(),v.source.label()
   scope=[(field.source.label()+' field',raw(field)) for field in fields]
   if v.mode=='must-not' and u.mode in ('must','may'):
    forbid=u.mode=='may'
    yield query('forbidden' if forbid else 'duties',scope+[(la,raw(u)),(lb,NOT(raw(v)) if forbid else raw(v))],'unsat' if forbid else 'sat',[(la,a),(lb,b)],[u,v])
   if u.mode==v.mode=='must' and (p.vars(u.effect)&p.vars(v.effect) or u.frame=="meeting" and {"members present","sitting members"}<={x.measure for x in p.vars(u.effect)|p.vars(v.effect)}):
    joint=AND(a,b)
    yield query('cross',scope+[(la,raw(u)),(lb,raw(v)),(la+' effect',u.effect),(lb+' effect',v.effect)],'unsat',[(la,AND(joint,u.effect)),(lb,AND(joint,v.effect))],[u,v])

 import classes
 yield from classes.asks(p)
 import ballot
 yield from ballot.asks(p)
 import seats
 yield from seats.asks(p)
 import council
 yield from council.asks(p)
 import agecase
 yield from agecase.asks(p)

def generated(p,limit=512):
 for n,q in enumerate(questions(p)):
  if n==limit:p.drop['query overflow']+=1;break
  yield q
 import voyage
 yield from voyage.asks(p)
 import dates
 yield from dates.asks(p)
 import medium
 yield from medium.asks(p)
 import service
 yield from service.asks(p)

def contrasts(p,q):
 """Each extra check C & not D must imply not (C & D). Not a
    nonvacuity filter. Named controls can check that separately."""
 k=q.kind;ts=q.test
 def flip(i):
  label=ts[i][0]
  return (label+' flipped; others held',AND(*(NOT(e) if j==i else e for j,(_,e) in enumerate(ts))))
 # Tests in the generic generator put field(s) first. Don't kill
 # the field to get a cheap negative. Preserve decision priority.
 if k=='gap':
  if len(ts)>1:yield (ts[0][0]+' covered',AND(ts[0][1],NOT(AND(*(e for _,e in ts[1:])))))
  return
 if k=='cross':
  for i in (len(ts)-2,len(ts)-1):yield flip(i)
  return
 if k=='impossible':
  # Keep the main guard, remove the entire final linked guard,
  # not only one of its atoms. Labels have /position suffix.
  label=ts[-1][0].rsplit(' /',1)[0]
  a,b=[],[]
  for l,e in ts:(b if l.rsplit(' /',1)[0]==label else a).append(e)
  yield (label+' requirement fails',AND(*a,NOT(AND(*b))))
  return
 if k=='definition' and p.rules[q.rules[0]].frame!='genus':
  # Keep the term, test failing the other conditions. When only
  # the term occurs the contrast may be empty under this reading.
  a,b=[],[]
  for l,e in ts:
   (a if ' field /' in l or p.vars(e)&p.defined.keys() else b).append(e)
  yield (ts[0][0]+' inside definition',AND(*a,NOT(AND(*b))))
  return
 if k.startswith('special:'):return # dates.live3 already does exactly this
 if k.startswith(("medium:","service:")):
  for label,e in q.controls:yield label+"; fixed case type",e
  return
 if k.startswith('capacity:'):
  yield flip(2)  # hold power carve-out and permit; violate age rule
  return
 if k.startswith('voyage:definition'):
  # Young person; preserve all except explicit lower age test.
  label,e=ts[0];tests=terms(e);lo=[t for t in tests if type(t)==str and p.atoms[t].op=='>']
  assert len(lo)==1
  yield (label+' not over minimum',AND(*(t if t not in lo else NOT(t) for t in tests)))
  return
 if k=='roster':yield flip(0);return # chair not included
 if k in ('split','turnout','turnout-extra'):
  i=3 if k=='turnout-extra' else 2
  # Flip the equality, not participation, quorum, or the scenario.
  l,e=ts[i];g,zero=e[1:] if k=='turnout-extra' else (e,True);_,tie,positive=g
  yield (l+' unequal',AND(*(f for j,(_,f) in enumerate(ts) if i!=j),NOT(tie),positive,zero))
  return
 if k in ('support','voyage:priority'):yield flip(len(ts)-2);return
 # duties, forbidden, shadow, swallowed, genus, extra meeting,
 # voyage medical: live first trigger, reverse the final screen.
 assert k in ('duties','forbidden','shadow','swallowed','definition','entailment','meeting-extra','voyage:forbidden','voyage:staffing'), k
 yield flip(len(ts)-1)

def limited(p,limit=512):
 for q in generated(p,limit):
  q.contrast=list(contrasts(p,q));yield q
