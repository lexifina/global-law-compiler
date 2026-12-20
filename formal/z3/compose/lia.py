"""Untrusted hint finder. Kernel checks Guard holds on the exact displayed
term, NOT the interpretation, extraction, variable names or manifest links.
Counterexamples to an implication must instead carry a verified witness.
"""
from pathlib import Path
from emit import tr
from ir import *
from run import Engine,extract,cvc_check
import gzip,z3

# Mirror Lia.unfoldRows, using (constant, sorted [(index,coeff)]) for the
# difference lhs-rhs. Drop flag literals even on contradictory branches.
def rows(d,limit=256):
 atoms=d['atoms'];vs=d['vars']
 def pair(a,b):
  if len(a)*len(b)>limit:raise ValueError('large')
  return [x+y for x in a for y in b]
 def go(f,s=True):
  if type(f)==bool:return [[]] if s==f else []
  if type(f)==str:
   a=atoms[f];v=a['var'];o=a['op'];y=a['value']
   if v['unit']=='bool':return [[]]
   k=0;terms=Counter({vs.index(v):1})
   if type(y)==int:k=-y
   elif 'terms'in y:
    k=-y['constant']
    for m,t in y['terms']:terms[vs.index(t)]-=m
   else:terms[vs.index(y)]-=1
   def row(sign,shift):return (k*sign+shift,tuple((i,w*sign) for i,w in sorted(terms.items()) if w))
   if o=='=':return [[row(1,0),row(-1,0)]] if s else [[row(-1,1)],[row(1,1)]]
   sign=(-1 if o[0]=='>'else 1)*(1 if s else -1)
   return [[row(sign,int(s==(len(o)==1)))]]
  op,*args=f
  if op=='not':return go(args[0],not s)
  if op=='iff':
   a,b=args;return go(AND(NOT(AND(a,NOT(b))),NOT(AND(b,NOT(a)))),s)
  assert op in ('and','or')
  product=s==(op=='and');out=[[]] if product else []
  for e in args:
   a=go(e,s);out=pair(out,a) if product else out+a
   if len(out)>limit:raise ValueError('large')
  return out
 return go(AND(*(e for _,e in d['formulas'])))

def find(rs):
 # Search for a linear combination with all variable coefficients zero,
 # positive constant. No solver or manifest assumption in the proof.
 m=z3.SolverFor('QF_LIA');m.set(timeout=300)
 x=[z3.Int(f'h{i}')for i in range(len(rs))];slots=defaultdict(list)
 for z,(k,ts)in zip(x,rs):
  m.add(z>=0)
  for i,w in ts:slots[i].append(z*w)
 m.add(sum(k*z for z,(k,t)in zip(x,rs))>=1)
 for t in slots.values():m.add(sum(t)==0)
 if m.check()!=z3.sat:return []
 sol=m.model();return [(j,w)for j,z in enumerate(x)if(w:=sol[z].as_long())]

def hints(d):
 cache={};out=[]
 for rs in rows(d):
  t=tuple(rs)
  if t not in cache:cache[t]=find(rs)
  out.append(cache[t])
 return out

def entries():
 from dates import asks
 from testdates import twin,raw
 for case,a in [('held',raw),('57 days',twin({1:[57,20,57,20]})),('53 days',twin({19:[53,30]}))]:
  p=extract(a);eng=Engine(p)
  for i,q in enumerate(asks(p)):
   if case!='held' and i!=3:continue
   z=eng.answer(q);assert z['verdict']=='UNKNOWN'
   fs=[p.bg[j][:2] for j in z['background_indices']]+q.test
   # held: keep both tight SAT controls in addition to slack deadlines;
   # require that deleting any one core member restores consistency.
   def one(key,fs,res):
    assert cvc_check(p,[e for _,e in fs])==res
    return dict(id=a['act_id'],kind=q.kind,case=key,result=res,
                **tr(json.loads(dump(p.atoms)),fs))
   yield one(case,fs,z['positive']['result'])
   if case=='held' and i==3:
    for j in range(4):
     r=len(fs)-4+j
     yield one('remove t'+str(j),fs[:r]+fs[r+1:],'sat')

def emit(folder,it):
 folder=Path(folder);folder.mkdir(exist_ok=True)
 inputs=[];ct=Counter();reject=set()
 with gzip.open(folder/'claims.gz','wt',compresslevel=4)as w:
  for d in it:
   h=hints(d);s=d.pop('g');expected=d['result']=='unsat'
   assert expected==all(h),d['kind']
   # For the same-shaped SAT controls, challenge with every positive
   # weight from the genuine UNSAT proof (not trivially empty hints).
   old=not expected and not d['case'].startswith('remove')
   if old:h=inputs[0][1]
   triple=(s,h,expected)
   if triple not in inputs:inputs.append(triple)
   if old:reject.add(inputs.index(triple))
   w.write(dump(dict(**d,reused=old,index=inputs.index(triple),hints=h))+'\n');ct[d['result']]+=1
 assert len(reject)==4;print(ct,'distinct',len(inputs),'reject reused proof on',sorted(reject))
 code='\nnamespace Compose.Lia\n'
 for i,(g,h,b) in enumerate(inputs):
  code+=f'''def g{i} : Guard := {g}
def h{i} : List Hint := {h}
set_option maxRecDepth 4096 in
set_option maxHeartbeats 4000000 in
'''
  if b:
   code+=f'''theorem closed{i} (a : Env) (c : Nat → Prop) : ¬g{i}.holds a c :=
  certificate _ h{i} (by decide +kernel) a c
#print axioms closed{i}
'''
  else:
   code+=f'''example : verify g{i} h{i} = false := by decide +kernel
'''
 code+='end Compose.Lia\n'
 (folder/'check.leanpart').write_text(code)

if __name__=='__main__':emit('fmcert',entries())
