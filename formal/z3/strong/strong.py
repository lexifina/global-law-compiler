"""strong/1 — span-bound rule packets and conditional questions. No admissions."""
import sys,json,datetime,hashlib,copy,operator
from fractions import Fraction as Q
from functools import reduce
V='strong/1'
ROLES=set('who mode what when quantity population period effect reference condition exception number unit date list event definition priority scope band'.split())
def require(x,msg='domain'):
 if not x:raise ValueError(msg)
def digest(x):return hashlib.sha256(x.encode()).hexdigest()
def rule(text,**source):
 require(isinstance(text,str) and text,'text');source.setdefault('origin','reader')
 require(source['origin'] in ('tree','index','reader'),'origin')
 source['sha256']=digest(text)
 return dict(version=V,text=text,source=source,fields=[])
def add(r,role,value,start,end,**meta):
 require(r['version']==V and role in ROLES,'role')
 require(type(start)==type(end)==int and 0<=start<end<=len(r['text']),'span')
 require(value is not None and (role!='mode' or value in ('may','must','must_not')),'value')
 f=dict(role=role,value=value,start=start,end=end,**meta);json.dumps(f,allow_nan=False)
 r['fields'].append(f);return f
def validate(r):
 require(r['version']==V,'version');z=rule(r['text'],**r['source']);require(z['source']==r['source'],'source drift')
 for f in r['fields']:add(z,**f)
 return True
def bind(kind,op,rules,**args):
 require(rules and all(validate(r) for r in rules),'rules')
 return dict(version=V,kind=kind,op=op,rules=rules,args=args)
def replay(q):
 require(q['version']==V,'version');out=ask(q['kind'],q['op'],**q['args']);anchors=[]
 for r in q['rules']:
  validate(r);anchors.append(dict(source=r['source'],fields=[dict(f,words=r['text'][f['start']:f['end']]) for f in r['fields']]))
 require(anchors,'rules');out['anchors']=anchors;return out

def _seq(x):require(type(x) in (list,tuple),'sequence');return x
def _int(x):require(type(x)==int,'integer');return x
def _q(x):require(type(x) in (str,int,Q),'use exact integers or fractions');return Q(x)
def _date(x):return datetime.date.fromisoformat(x).toordinal() if type(x)==str else _int(x)
def _z():
 try:import z3
 except ImportError:
  sys.path.append('/data/lint/work/formal/env/lib/python3.12/site-packages');import z3
 return z3

def _solve(base,claim,variables):
 z=_z();s=z.Solver();s.set(timeout=3000);s.add(*base);require(s.check()==z.sat,'empty or unresolved universe')
 s.add(claim);c=s.check();require(c!=z.unknown,'timeout')
 if c==z.unsat:return None
 m=s.model();return {k:(v.as_long() if z.is_int_value(v) else str(v)) for k,x in variables.items() for v in [m.eval(x,model_completion=True)]}

def _run(k,op,p):
 # finite closed contracts; False means a refuted existential, not a claim about the statute
 if (k,op)==('A','sum'):
  a=list(map(_q,_seq(p['parts'])));w=_q(p.get('whole',100));require(a and w>0)
  if sum(a)!=w:return dict(total=str(sum(a)),whole=str(w)),f"The stated parts {' + '.join(map(str,a))} total {sum(a)}, not {w}."
 elif k=='A' and op in ('quorum','vote','over'):
  n=_int(p['size']);require(n>0)
  if op=='quorum':
   h=_int(p['required']);require(h>=0)
   if h>n:return dict(all=n,required=h),f'Even all {n} members together fall short of {h}.'
   return
  # Four Venn cells for nested sets. Every nonnegative solution is realised by distinct members.
  z=_z();a,b,c,d=z.Ints('absent abstain no yes');counts=dict(all=a+b+c+d,present=b+c+d,cast=c+d,yes=d)
  lo=_int(p.get('quorum',1));require(0<=lo<=n)
  x=counts[p.get('numerator','yes')];y=counts[p.get('denominator','present')]
  base=[a>=0,b>=0,c>=0,d>=0,counts['all']==n,counts['present']>=lo,y>0]
  r=_q(p.get('ratio','1/2'));strict=p.get('strict',True);require(type(strict)==bool and r>=0)
  if op=='over':
   m=_solve(base,x>y,counts)
   if m:return m,f"Of {n} members, {m['present']} attend, {m['cast']} vote, {m['yes']} agree. The numerator {p.get('numerator','yes')} exceeds {p.get('denominator','present')}."
  else:
   h=(operator.gt if strict else operator.ge)(x*r.denominator,y*r.numerator)
   m=_solve(base,h,counts)
   if m is None:return dict(all=n,unanimous_attending=n,yes=n,required_ratio=str(r),strict=strict),f"No allocation of the {n} members with quorum {lo} can reach the stated {'strict ' if strict else ''}threshold {r}."
 elif (k,op)==('B','bounds'):
  a,b=_q(p['lower']),_q(p['upper'])
  if a>b:return dict(lower=str(a),upper=str(b)),f'The lowest permitted value, {a}, is above the ceiling {b}.'
 elif (k,op)==('B','ladder'):
  vs=list(map(_q,_seq(p['values'])));require(len(vs)>1)
  for i,(a,b) in enumerate(zip(vs,vs[1:]),1):
   if b<a:return dict(rung=i+1,before=str(a),after=str(b)),f'From rung {i} to {i+1} the result falls from {a} to {b}.'
 elif (k,op)==('C','window'):
  x,y=p['start'],p['end'];require(type(x)==type(y))
  if _date(x)>_date(y):return dict(start=x,end=y),f'On {x}, the first possible start, the last allowed day {y} has already passed.'
 elif (k,op) in [('C','order'),('D','cycle')]:
  edges=_seq(p['edges']);require(edges and all(len(_seq(e))==2 for e in edges),'no edges');adj={}
  for u,v in edges:
   require(type(u)==type(v)==str and u and v);adj.setdefault(u,[]).append(v);adj.setdefault(v,[])
  seen=set();path={}
  for a in adj:
   if a in seen:continue
   stack=[(a,iter(adj[a]))];path[a]=0
   while stack:
    u,it=stack[-1];v=next(it,None)
    if v is None:stack.pop();path.pop(u);seen.add(u);continue
    if v in path:
     cycle=[x for x,_ in stack[path[v]:]]+[v]
     return dict(chain=cycle),f"Strict precedence {' before '.join(cycle)} puts {v} before itself."
    if v not in seen:path[v]=len(stack);stack.append((v,iter(adj[v])))
 elif (k,op)==('E','meaning'):
  need=p['need'];items=p['provides'];require(type(need)==type(items)==list and need and all(type(x)==str and x for x in need+items))
  for x in need:
   if x not in items:return dict(missing=x,provided=items),f"The citation requires {x}; the supplied closed inventory of the target ({', '.join(items) or 'empty'}) lacks it."
 elif (k,op)==('E','moved'):
  x,y=p['cited'],p['actual'];require(type(x)==type(y) and type(x) in (str,int) and str(x) and str(y))
  if x!=y:return dict(cited=x,actual=y),f'The reference still selects {x}; the independently matched provision is at {y}.'
 else:return _interval(k,op,p)

def _interval(k,op,p):
 # compressed complete enumeration. Piecewise-constant truth changes only at a boundary.
 require((k,op) in [('B','bands'),('D','guard'),('F','wider'),('F','clash')],'unsupported question')
 step=_q(p.get('step',1));require(step>=0)
 def norm(a):
  if a is None:return None
  a=_q(a);require(not step or not a%step,'off grid')
  return int(a) if a.denominator==1 else a
 def rng(ab):
  a,b=map(norm,_seq(ab));require(a is None or b is None or a<=b,'empty input interval');return a,b
 def has(ab,x):
  a,b=ab;return (a is None or a<=x) and (b is None or b>=x)
 if k=='B':
  domain=rng([p['lo'],p['hi']]);ranges=list(map(rng,p['bands']));require(ranges)
  test=p.get('test','either');require(test in ('gap','overlap','either'))
 elif k=='D':
  domain=(None,None);inc=list(map(rng,p['ranges']));exc=list(map(rng,p.get('unless',[])));require(inc);ranges=inc+exc
 else:
  domain=(None,None);ranges=[rng(p[key]) for key in (('basis','child') if op=='wider' else ('left','right'))]
  if op=='clash':require(type(p['a'])==type(p['b']) and type(p['a']) in (str,int),'effects')
 cuts=sorted({x for pair in ranges+[domain] for x in pair if x is not None})
 cases=set(cuts)|{0}
 if cuts:
  cases.update([cuts[0]-(step or 1),cuts[-1]+(step or 1)])
  for a,b in zip(cuts,cuts[1:]):cases.add(a+step if step else Q(a+b)/2)
 for x in sorted(cases):
  if not has(domain,x):continue
  v=int(x) if x==int(x) else str(x)
  if k=='B':
   hits=[i+1 for i,r in enumerate(ranges) if has(r,x)];n=len(hits)
   if n!=1 and test in ('either','overlap' if n else 'gap'):
    return dict(x=v,hits=hits),f'At {v}, '+('bands '+', '.join(map(str,hits))+' all apply.' if n else 'none of the bands applies.')
  elif k=='D':
   if all(has(r,x) for r in inc) and not any(has(r,x) for r in exc):return
  else:
   l,r=(has(ab,x) for ab in ranges)
   if op=='wider' and r and not l:return dict(x=v),f'At {v} the child rule applies but its stated basis does not.'
   if op=='clash' and l and r and p['a']!=p['b']:return dict(x=v,a=p['a'],b=p['b']),f"At {v}, both rules apply and give {p['a']} and {p['b']}."
 if k=='D':return dict(test_points=[str(x) for x in sorted(cases)]),f'No value meets all of {inc} once the exclusions {exc} are removed. One representative of each cell was checked.'

_KEYS={'sum':'parts whole','vote':'size quorum numerator denominator ratio strict','over':'size quorum numerator denominator ratio strict','quorum':'size required','window':'start end','order':'edges','cycle':'edges','guard':'ranges unless step','bands':'bands lo hi test step','bounds':'lower upper','ladder':'values','meaning':'need provides','moved':'cited actual','clash':'left right a b step','wider':'basis child step'}
def _plant(op,p):
 if op=='sum':return dict(whole=str(sum(map(_q,p['parts']))+1 if sum(map(_q,p['parts']))>=0 else 1))
 if op=='quorum':return dict(required=p['size']+1)
 if op=='vote':return dict(strict=True,ratio=p['size'])
 if op=='over':return dict(size=max(p['size'],2),numerator='all',denominator='yes')
 if op=='window':return dict(start=_date(p['end'])+1,end=_date(p['end']))
 if op in ('order','cycle'):return dict(edges=list(p['edges'])+[p['edges'][0][::-1]])
 if op=='guard':return dict(unless=[[None,None]])
 if op=='bands':
  if p.get('test')=='gap':
   a=p['lo'] if p['lo']!=None else p['hi'] if p['hi']!=None else 0
   return dict(bands=[[None,str(_q(a)-(_q(p.get('step',1)) or 1))]]*len(p['bands']))
  return dict(bands=list(p['bands'])+[[p['lo'],p['hi']]]*2)
 if op=='bounds':return dict(lower=str(_q(p['upper'])+1))
 if op=='ladder':return dict(values=[str(_q(p['values'][1])+1),*p['values'][1:]])
 if op=='meaning':return dict(provides=[x for x in p['provides'] if x!=p['need'][0]])
 if op=='moved':return dict(actual=p['cited']+('!' if type(p['cited'])==str else 1))
 if op=='clash':return dict(right=p['left'],b=p['a']+('!' if type(p['a'])==str else 1))
 if op=='wider':return dict(basis=[0,0],child=[None,None])

def ask(kind,op,**args):
 out=dict(kind=kind,op=op,status='unknown',case={},words='')
 try:
  require(not set(args)-set(_KEYS[op].split()),'unknown parameter')
  hit=_run(kind,op,args)
  if hit:out.update(status='candidate',case=hit[0],words=hit[1],nonempty=True)
  else:
   change=_plant(op,args);plant=_run(kind,op,{**args,**change});require(plant,'positive control not detected')
   out.update(status='clear',nonempty=True,control=change,words='No witness on the supplied domain. A planted change produced a witness.')
 except (KeyError,ValueError,TypeError,IndexError,ZeroDivisionError,OverflowError,ImportError) as e:out['words']=f'Not decided: {e}'
 return out
