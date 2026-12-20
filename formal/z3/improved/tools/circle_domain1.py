"""proofimp-z3-20261217-1905.
Exact slot sensitivity for two-scenario programs with <=1 guard of each polarity per step.
Use only for software controls; the schema of rules is not a reading of law.
"""
from pathlib import Path as P
import json,sys,collections,itertools,runpy,random
from copy import deepcopy
sys.path.insert(0,str(P(__file__).resolve().parent))
import plain_circle_a1 as plain
from share_window1 import Cache,H,wire
assert __debug__
C=collections.Counter
schema=P(__file__).resolve().parents[4]/'kit/formal/schema.py'
assert H(schema.read_bytes())=='8c88825e5b6d1c9945af6f7179ab320f228638891ec98f390df1744b56358eb5'
validate=runpy.run_path(str(schema))['validate']

def packed(r,strict=True):
 if strict:validate('circle',r)
 v=deepcopy(r)
 for s in v['steps']:
  for side in ('no','yes'):
   s[side]=[[max(a,0),min(b,1)] for a,b in s[side] if a<=1 and b>=0]
 return plain.compute(tuple(map(plain.compile_step,v['steps'])))

def scalar(r):
 def fix(x,b):
  y=b
  for s in r['steps']:
   if any(a<=x<=z for a,z in s['yes']): y=1
   elif any(a<=x<=z for a,z in s['no']): y=0
   elif s['otherwise']=='invert': y=1-y
  return b==y
 return tuple(tuple(b for b in range(2) if fix(x,b)) for x in range(2))

def hit(p):return any(len(t)!=1 for t in p)
def slots(r):
 d={}
 for j,s in enumerate(r['steps']):
  assert len(s['no'])+len(s['yes'])<=2 and all(len(s[k])<=1 for k in ('no','yes'))
  d['flip'+str(j)]=int(s['otherwise']=='invert')
  for k in ('no','yes'):
   if s[k]:
    lo,hi=s[k][0];assert 0<=lo<=hi<=1
    d[f'{k}{j}_0_from']=lo;d[f'{k}{j}_0_to']=hi
 return d

def fill(keys,values):
 d=dict(zip(keys,values,strict=True)); steps=[]
 while (f:='flip'+str(len(steps))) in d:
  s={'otherwise':['copy','invert'][d[f]]}
  for k in ('no','yes'):
   p=f'{k}{len(steps)}_0_';s[k]=[[d[p+'from'],d[p+'to']]] if p+'from' in d else []
  steps.append(s)
 return dict(steps=steps)

def collect(r):
 d=slots(r); keys=list(d); assert fill(keys,d.values())==r
 choices=[range(2) if k.startswith('flip') else range(-2,4) for k in d]
 # Minimum and maximum exterior representatives are needed only for disjointness.
 pool=[{},{}];counts=[0,0];base=packed(r);assert base==scalar(r)
 for v in itertools.product(*choices):
  if any(v[j]>v[j+1] for j,k in enumerate(d) if k.endswith('_from')):continue
  t=fill(keys,v);p=scalar(t);assert p==packed(t,False)
  ok=all(not (max(a,c)<=min(b,e)) for s in t['steps'] for a,b in s['yes'] for c,e in s['no'])
  try:assert packed(t)==p and ok
  except ValueError as exc:assert str(exc)=='conflicting external facts' and not ok
  diff=sum(1<<j for j,k in enumerate(keys) if v[j]!=d[k])
  for i in range(1+int(ok)):
   pool[i].setdefault((diff,p),v);counts[i]+=1
 return d,base,pool,counts

def profile(d,base,pool):
 n=len(d);keys=list(d);full=(1<<n)-1
 def names(mask):return [k for j,k in enumerate(keys) if mask>>j&1]
 bad={'table':{},'hit':{}}
 for (diff,p),v in pool.items():
  if p!=base: bad['table'].setdefault(diff,(v,p))
  if hit(p)!=hit(base):bad['hit'].setdefault(diff,(v,p))
 def witness(m,k):
  return next((row for diff,row in bad[k].items() if not diff&m),None)
 def sufficient(k):
  sets=[]
  for m in range(full+1):
   if any(old&m==old for old in sets):continue
   if not witness(m,k):sets.append(m)
  return sets
 def replay(w):
  if not w:return None
  v,p=w
  return dict(changes={key:y for key,y in zip(d,v) if d[key]!=y},points=p,hit=hit(p))
 ans={}
 frees=[[k] for k in d]+[[k,k[:-4]+'to'] for k in d if k.endswith('_from')]
 for k in bad:
  minimal=sufficient(k);assert minimal
  cores=[]
  for m in minimal:
   drops={key:replay(witness(m^(1<<keys.index(key)),k)) for key in names(m)}
   assert all(drops.values());cores.append(dict(keep=names(m),delete=drops))
  ans[k]=dict(cores=cores,release={','.join(group):replay(witness(full-sum(1<<keys.index(key) for key in group),k)) for group in frees})
 tables={}
 for (diff,p),v in pool.items():tables.setdefault(wire(p).decode(),replay((v,p)))
 ans['tables']=tables
 assert set(x['hit'] for x in tables.values())=={False,True}
 return ans

def compare(r):
 d,base,pools,counts=collect(r);a,b=[profile(d,base,p) for p in pools]
 c=C();assert set(b['tables'])<=set(a['tables'])
 for k in ('hit','table'):
  for tag,x in [('relaxed',a),('schema',b)]:
   cores=x[k]['cores'];c[tag+'_'+k+'_minimal']=len(cores)
   c[tag+'_'+k+'_deletions']=sum(len(u['keep']) for u in cores)
  if [u['keep'] for u in a[k]['cores']]!=[u['keep'] for u in b[k]['cores']]:c['forms_changed_'+k]=1
  for key,m in a[k]['release'].items():
   typ='pair' if ',' in key else 'single';n=b[k]['release'][key];assert not n or m
   c[typ+'_'+k+'_tested']+=1;c[typ+'_'+k+'_changes']+=int(bool(n));c[typ+'_'+k+'_relaxed_only']+=int(bool(m) and not n)
 return dict(rules=r,slots=d,base=base,representatives=counts,relaxed=a,schema=b,stats=c)

def projection():
 # Four endpoint order types relative to the axis, plus one spare rank on either side.
 db=Cache(); names='abcd'; bg=['(<= a b)','(<= c d)']
 # No endpoint cap needed for the implication. The image satisfies the stricter cap.
 def separate(a,b,c,d):return f'(or (< {b} {c}) (< {d} {a}))'
 sep=separate(*names)
 def maps(dist):
  def f(x):
   left,right=('(< b c)','(< d a)') if x in 'ab' else ('(< d a)','(< b c)')
   minus='(ite '+left+' (- 2) (- 1))' if dist else '(- 1)'
   plus='(ite '+right+' 3 2)' if dist else '2'
   return f'(ite (< {x} 0) {minus} (ite (> {x} 1) {plus} {x}))'
  return list(map(f,names))
 def attack(args):
  a,b,c,d=args;claims=[f'(<= {a} {b})',f'(<= {c} {d})',f'(= {sep} {separate(*args)})']
  for x,y in zip(names,args):
   claims+=[f'(<= (- 2) {y})',f'(<= {y} 3)']
   for j in '01':
    for op in ('=','<','>'):claims.append(f'(= ({op} {x} {j}) ({op} {y} {j}))')
  return '(not (and '+' '.join(claims)+'))'
 clean=attack(maps(True));bug=attack(maps(False));tests=[('ordered',[],'sat'),('conflict allowed in diagnostic',[f'(not {sep})'],'sat'),('valid',[sep],'sat'),('rank failure',[clean],'unsat')]
 # Min radius in integer ticks OUTSIDE [0,1].
 for side,v in [('left',[-2,-2,-1,0]),('right',[1,2,3,3])]:
  # Name which side actually collapsed, not merely the side of the first interval.
  half='(and (< b c) (< c 0))' if side=='left' else '(and (< b c) (> b 1))'
  fault=[sep,bug,half];inside=[f'(and (<= (- 1) {x}) (<= {x} 2))' for x in names]
  pin=[f'(= {x} {y if y>=0 else "(- "+str(-y)+")"})' for x,y in zip(names,v)]
  tests.extend([(side+' attained',fault+pin,'sat'),(side+' smaller',fault+inside,'unsat'),(side+' repaired',pin+[clean],'unsat')])
 tests.append(('any order smaller',[sep,bug]+inside,'unsat'))
 # Tight even if we allow arbitrary remapping, not necessarily monotone:
 # keep an interval strictly straddling the axis and one disjoint from it.
 # This asks for the full signature (stronger than locks to the particular original).
 wide=['(< a 0)','(> b 1)',sep]
 for r in [1,2]:
  limit=[f'(and (<= (- {r}) {x}) (<= {x} {r+1}))' for x in names]
  tests.append((f'strict straddle plus disjoint, radius {r}',wide+limit,'sat' if r==2 else 'unsat'))
 db.section('guards','Int',names,bg,tests)
 return db

# Paired calls hide the source label and desired verdict. Contract is schema acceptance
# and the exact table (None means rejection; an empty point set is a real result).
def deck(r):
 # New step, followed by fully overriding resets so the defect cannot affect the result.
 w=lambda a,b,c,d:dict(yes=[[a,b]],no=[[c,d]],otherwise='copy')
 tail=w(1,1,0,0)
 for name,a,b,c,d in [('left',-2,-2,-1,0),('right',1,2,3,3),('across',-2,-1,0,1),('far',-10**30+1,-4,-3,-2)]:
  for rev in (False,True):
   for touch in (False,True):
    # b=c introduces a single point of overlap, including exterior-only errors.
    step=w(a,c if touch else b,c,d)
    if rev:step['yes'],step['no']=step['no'],step['yes']
    t={'steps':r['steps']+[step,tail]}
    yield name,t,None if touch else ((0,),(1,))

def stamped(p):return H(wire(p))
def panel(forms):
 rows=[(key,*case) for key,f in forms.items() for case in deck(f['rules'])];random.Random(1905).shuffle(rows)
 def check(f,r):
  try:return f(r)
  except ValueError:return None
 def late(r):
  # Clipping before checking consistency loses conflicts outside the observation window.
  for s in r['steps']:
   for x in (0,1):
    if all(any(a<=x<=b for a,b in s[k]) for k in ['yes','no']):raise ValueError
  return packed(r,False)
 def rank1(r):
  v=deepcopy(r)
  for s in v['steps']:
   for k in ['yes','no']:s[k]=[[max(-1,min(2,x)) for x in pair] for pair in s[k]]
  return packed(v)
 def sweep(r):
  # For the deck's typed closed intervals, inclusive events open before closing at ties.
  for s in r['steps']:
   events=sorted((x,i,k) for k in ('no','yes') for t in s[k] for i,x in enumerate(t));active=C()
   for x,i,k in events:
    active[k]+=1-2*i
    if active['yes'] and active['no']:raise ValueError
  return scalar(r)
 fs=dict(clip_first=late,one_rank=rank1,schema_first=packed,events=sweep)
 pred={k:[check(f,r) for _,_,r,_ in rows] for k,f in fs.items()}
 cards=[];stats={};
 for i,(key,name,r,y) in enumerate(rows):
  assert pred['events'][i]==pred['schema_first'][i]==y
  cards.append(dict(form=key,side=name,case=stamped(r),expected=y,predicted={k:p[i] for k,p in pred.items()}))
  for k,p in pred.items():
   verdict=('TP' if p[i] is None else 'FN') if y is None else ('TN' if p[i]==y else 'FP')
   stats.setdefault(k,C())[verdict]+=1
 assert len({x['case'] for x in cards})==len(cards)
 return cards,stats
