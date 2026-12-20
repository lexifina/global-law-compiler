"""Outside reference on the synthetic schedule ONLY. Topological order known by construction; no reliance on compiler order, AST evaluation, edge labels, spans or generated controls for truth."""
import os,sys,time,json,hashlib,itertools as it,operator as op
from pathlib import Path as P
r=P('proofs/register').resolve();os.chdir('compose');sys.path.insert(0,'.');from run import *
from copy import deepcopy as D
t=time.monotonic();sha=lambda b:hashlib.sha256(b).hexdigest(); h=lambda p:sha(p.read_bytes());H={str(p):h(p) for p in sorted(P('.').glob('*.py'))};print(H['compose.py'],flush=True)
# ascending index = dependent first; higher position has higher priority
numbers=[90,5,12,1,7]; ids=list(map(str,numbers));marks=['§'+n for n in ids]
axes=['resident','employee','age','service','relative']; literals=['resident','employed','age >= 18 years','service < 6 months','related']
edges=list(it.combinations(range(4),2)); pOrder=[0,1,2,3,4]; modes=['must','must not','must','must not','field'];pair=list(it.product([0,2],[1,3]));B=range(2)
def ex(mask,rev):
 txt=['§%s [gb]: person %s apply if %s'%(n,m,x)for n,m,x in zip(numbers,modes,literals)]
 for bit,(i,j)in enumerate(edges):
  if (mask>>bit)&1:
   if rev:txt[j]+='; notwithstanding '+marks[i]
   else:txt[i]+='; subject to '+marks[j]
 return dict(lang='en',schedule=ids,pp=[dict(prov_id=ids[i],text=txt[i]) for i in (pOrder if not rev else [4,2,0,3,1])])
# Small complete truth table on this domain: 17/18 and 6/5 are boundary representatives.
def case(b):return dict(zip(axes,[*map(bool,b[:2]),17+b[2],6-b[3],bool(b[4])]))
def active(b,mask):
 z=[None]*4
 for i in range(3,-1,-1):z[i]=bool(b[4] and b[i] and not any(z[j] for k,(a,j) in enumerate(edges) if i==a and (mask>>k)&1))
 return z
def truth(a,p,e):
 if type(e)==bool:return e
 if type(e)==str:
  v=p.atoms[e];assert v.var.subject=='person' and v.var.frame=='schedule:gb' and v.var.when=='case-day'
  return {'=':op.eq,'<':op.lt,'>=':op.ge}[v.op](a[v.var.measure],v.value)
 k,*fs=e;ls=[truth(a,p,f)for f in fs]
 if k=='and':return all(ls)
 if k=='not':assert len(ls)==1;return not ls[0]
 raise AssertionError(e)
C=Counter();rows=[];F=[];masks=list(it.product(range(64),B))
for mask,rev in masks:
 s=ex(mask,rev);p=extract(s);e=Engine(p);assert e.background['result']=='sat' and not p.unknowns
 qs=list(limited(p));du={tuple(marks.index(x) for x in q.rules[:1])+ (ids.index(q.test[-1][0].split('[')[0]),): q for q in qs if q.kind=='duties'}
 assert set(du)==set(pair);gap,=[q for q in qs if q.kind=='gap'];C['sheets']+=1
 for (i,j),q in [*du.items(),((-1,-1),gap)]:
  z=e.answer(q);G=q.kind=='gap';fs=[q.f,q.contrast[0][-1]]+[f for k,f in q.controls]; flags=[]
  for b in it.product(B,repeat=5):
   v=case(b);a=active(b,mask);yes=bool(b[4] and not any(a));no=any(a)
   want=[yes,no]+[a[ids.index(x[1:])] for x,_ in q.controls] if G else [a[i] and a[j],a[i] and not a[j],a[i],a[j]]
   assert want==[truth(v,p,f)for f in fs],(mask,b,i,j,a,fs);flags.append(want);C['vectors']+=1;C['expressions']+=len(want)
  # Exact satisfiability on all inputs, not only produced witness. Background restricted to real domains only.
  sf=(*fs[:2],('not',q.f),*fs[2:]); keys=['positive','contrast0','negative']+['live'+str(n)for n in range(len(q.controls))]
  exp=list(map(any,zip(*flags)));exp.insert(2,not all(x[0] for x in flags));bg=[f for _,f,_ in p.bg]
  for key,f,y in zip(keys,sf,exp):
   c=cvc_check(p,bg+[f]);expected='sat' if y else 'unsat';res=z[key]['result'];C['solver_pairs']+=1
   if c!=expected or res!=expected:F.append((mask,rev,i,j,key,expected,res,c));continue
   if key=='contrast0':C['contrast_'+res]+=1
  if z['verdict']=='UNKNOWN':C['open']+=1
  else:assert z['hit']==exp[0];C['hit' if z['hit'] else 'no_hit']+=1
  rows.append([mask,rev,i,j,exp,z['verdict'],z.get('reason')]);C[q.kind]+=1
 if mask%16==15 and rev:print(mask,round(time.monotonic()-t,3),C,flush=True)
assert H=={x:h(P(x))for x in H};print('diff',len(F),F[:4]);(r/'pdags.json').write_text(json.dumps(dict(summary=C,hash=H,diff=F,roll=rows,seconds=time.monotonic()-t))+'\n')
