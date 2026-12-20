"""Proof search on the two large population LIA cores. Q0. No source claims."""
from fractions import Fraction as Q
import math,itertools,z3,json,hashlib,sys
from collections import Counter
import population,switch

def proof(rec,d):
 rows=list(map(tuple,rec['rows']));p=rec['projection'];bg,law,names=population.build(d,rows)
 # The two sources of the problem must agree byte for byte.
 core=p['steps']['core'];assert core['terms']==['stock']+p['core']
 source=[{**bg,**law}[k]for k in core['terms']]
 smt=p['header']+''.join('(assert '+z.sexpr()+')\n' for z in source)
 assert population.H(smt.encode())==core['sha256']
 heads={str(z):j for j,z in enumerate(names)};coeff=[];labels=[]
 # Each row is [c,[slot,k],...] for c+sum(k*x)<=0.
 def parse(z,m=1):
  if z3.is_int_value(z):return Counter({-1:m*z.as_long()})
  if z3.is_const(z):return Counter({heads[str(z)]:m})
  if z3.is_mul(z):
   u,v=z.children()
   if z3.is_int_value(v):u,v=v,u
   return parse(v,m*u.as_long())
  assert z3.is_add(z),z
  h=Counter()
  for x in z.children():h.update(parse(x,m))
  return h
 def walk(l,z):
  if z3.is_and(z):
   for u in z.children():walk(l,u)
  elif z3.is_or(z):
   t=[x for x in z.children()if not z3.is_false(x)];assert len(t)==1;walk(l,t[0])
  else:
   x,y=z.children();b=parse(x);b.update(parse(y,-1));assert z3.is_ge(z) or z3.is_le(z) or z3.is_eq(z)
   if z3.is_le(z)or z3.is_eq(z):coeff.append(b);labels.append(l)
   if z3.is_ge(z)or z3.is_eq(z):coeff.append(neg(b));labels.append(l)
 def neg(b):return Counter({k:-v for k,v in b.items()})
 for l,z in zip(core['terms'],source):walk(l,z)
 n=len(coeff);ix=lambda l:labels.index(l)
 hints=[];size=len(rows);seat=d['values']['seats']
 def imply(claim,cuts,last):
  hints.append((claim,cuts,last));coeff.append(claim)
 def majority(axis,label):
  gen={k:Counter({i:1 for i,r in enumerate(rows)if r[axis]==k})for k in dict.fromkeys(r[axis]for r in rows)}
  stock={k:sum(rows[i][4]for i in indices)for k,indices in gen.items()}
  order=sorted((Q(s,r),k)for k,s in stock.items()for r in range(1,seat+1))
  count=Counter(k for _,k in order[-seat:]);assert order[-seat-1][0]<order[-seat][0]
  pairs={k:ix(label)+i for i,k in enumerate(itertools.permutations(gen,2))}
  for j in gen:
   a=gen[j].copy();a[-1]=-count[j];steps=[];t=len(coeff)
   close=[(ix('seats'),1),(t,1)]
   for i in gen:
    if i==j:continue
    claim=neg(gen[i]);claim[-1]=count[i];r=pairs[j,i]
    # Wj*x_i + Wj >= Wi*x_j and x_j >= n_j+1
    assert coeff[r][-1]==-stock[j]
    steps.append((claim,stock[j],[(r,1),(t,stock[i])]))
    close.append((t+len(steps),1))
   imply(a,steps,close)
 majority(0,'regions');majority(2,'fields')
 t=len(coeff);f=d['values']['frac'];cap=Counter({j:1 for j in range(size,2*size)});cap[-1]=-(seat//f)
 imply(cap,[(cap,f,[(ix('limit'),1)])],[(t,1),(t+1,1)])
 # Nonnegative Farkas multipliers closing the remaining conflict over Q.
 w=[z3.Real('w'+str(i))for i in range(len(coeff))]
 s=z3.SolverFor('QF_LRA');s.set(timeout=10000);s.add([x>=0 for x in w]);s.add(z3.Sum(w)<=1)
 for j in range(-1,len(names)):
  val=z3.Sum([a[j]*x for x,a in zip(w,coeff)if a[j]])
  s.add(val>0 if j==-1 else val==0)
 result=s.check();assert result==z3.sat,result
 model=s.model();v=[model[x].as_fraction() for x in w];k=math.lcm(*(q.denominator for q in v))
 final=[(i,int(x*k))for i,x in enumerate(v)if x]
 return dict(core=core['sha256'],labels=labels,inputs=coeff[:n],derivations=hints,final=final)

def wire(x):
 def row(v):return [v[-1],[[i,k]for i,k in sorted(v.items())if i!=-1 and k]]
 return dict(x,inputs=list(map(row,x['inputs'])),derivations=[[row(c),[[[row(r),[d,h]]for r,d,h in cuts],last]]for c,cuts,last in x['derivations']])

def instances():
 a=json.load(open('p.test'));b=json.load(open('switch.json'))[1]
 d=population.read(json.load(open(population.PATH)));assert d==a['source']
 for rec,stock in [(a,population.make(d)),(b,switch.pair(d,1))]:
  assert list(map(tuple,rec['rows']))==stock
  yield wire(proof(rec,d))

if __name__=='__main__':
 for x in instances():print(json.dumps(x,separators=(',',':')))
