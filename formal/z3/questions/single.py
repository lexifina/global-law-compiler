"""Methods for the pre-translated comparison. The Z3 baseline always builds a formula;
uses neither the routed vote nor its certificates. Python alone means no solver calls.
None means unknown; true denotes exactly the positive symptom in the question.
"""
from route import T,external,plan
from logic import typecheck,primary
import itertools as it

def script(o,a):
 if o!='sat':return primary(o,a)
 # Pure Python: search only variables actually used; unit propagation and branching.
 def ok(cs):
  while cs:
   smallest=min(cs,key=len)
   if not smallest:return False
   def assume(u):return [c-{-u} for c in cs if u not in c]
   if len(smallest)>1:
    b=next(iter(smallest));return ok(assume(b)) or ok(assume(-b))
   cs=assume(next(iter(smallest)))
  return True
 return not ok([frozenset(c) for c in a])

def smt(o,a):
 import z3 as z
 n=z.IntVal;s=z.SolverFor('QF_IDL') if o=='diff' else z.Solver()
 def sym(w):return n(int.from_bytes(b'\1'+w.encode(),'big'))
 def decide(f,negative=False):
  s.add(f);r=s.check();return None if r==z.unknown else (r==z.unsat if negative else r==z.sat)
 def vec(v):return [sym(u) for u in v]
 if o=='dup':return decide(z.Not(z.Distinct(*vec(a[0]))))
 if o in ('repeat','skip'):
  x=vec(a[0]) if o=='repeat' else list(map(n,a))
  return decide(z.Or([i==j if o=='repeat' else i+1<j for i,j in it.pairwise(x)]))
 if o=='omit':
  x,y=map(vec,a);p=z.Int('position')
  return decide(z.And([n(len(y))==len(x)+1,p>=0,p<=len(x)]+[v==z.If(p>i,l,r) for i,(v,l,r) in enumerate(zip(x,y,y[1:]))]))
 if o=='balance':
  d=n(0);f=[]
  for c in a:d+=1 if c=='(' else -1;f.append(d<0)
  return decide(z.Or(f+[d!=0]))
 if o in ('absent','sets','subset'):
  l,r=map(vec,a)
  def missing(u,v):
   t=z.Int('item');return z.And(z.Or([t==i for i in u]),z.And([t!=j for j in v]))
  return decide(missing(l,r) if o=='absent' else missing(r,l) if o=='subset' else z.Or(missing(l,r),missing(r,l)))
 if o in ('ne','clash'):return decide(sym(a[0])!=sym(a[1]))
 if o=='short':return decide(n(a)==0)
 if o=='length':return decide(n(len(a))!=4)
 if o in ('date','weekday'):
  y,m,d=map(n,a[:3]);last=[31,z.If(z.And(y%4==0,z.Or(y%100!=0,y%400==0)),29,28),31,30,31,30,31,31,30,31,30,31]
  if o=='date':return decide(z.Not(z.And(y>0,y<=9999,d>0,z.Or([z.And(m==i,d<=u) for i,u in enumerate(last,1)]))))
  p=y-1;return decide((p*365+p/4-p/100+p/400+z.Sum([z.If(i<m,l,0) for i,l in enumerate(last,1)])+d-1)%7!=a[3])
 if o in ('gt','capacity','limit'):return decide(n(a[0])>a[1])
 if o=='floor':return decide(n(a[0])<a[1])
 if o in ('both','neither'):return decide(n(a[0])+a[1]==(2 if o=='both' else 0))
 if o=='outside':return decide(z.Or(n(a[0])<a[1][0],n(a[0])>a[1][1]))
 if o=='sum':return decide(z.Sum(list(map(n,a[1])))!=a[0])
 if o=='product':
  p,i,j,k,t=a;x=n(p);y=n(t)
  for _ in range(k):x*=i;y*=j
  return decide(x!=y)
 if o in ('gap','overlap','empty'):
  x=z.Int('value')
  def hit(p):return z.And(x>=p[0],x<=p[1])
  if o=='gap':return decide(z.And([hit(a[0])]+[z.Not(hit(p)) for p in a[1]]))
  if o=='overlap':return decide(z.AtLeast(*map(hit,a),2))
  return decide(z.And(list(map(hit,a))),True)
 if o=='defeat':
  x=z.Int('top');return decide(z.And([x>=i for i,j in a]+[z.Or([x==i for i,j in a if j==d]) for d in [-1,1]]))
 if o=='cycle':return decide(z.And([z.Int(str(i))<z.Int(str(j)) for i,j in a]),True)
 if o=='reach':
  h=lambda i:z.Bool('h'+str(i));(x,y),edges=a
  return decide(z.And([h(x),z.Not(h(y))]+[z.Implies(h(u),h(v)) for u,v in edges]))
 if o=='diff':return decide(z.And([z.Int(str(i))-z.Int(str(j))<=d for i,j,d in a]),True)
 if o=='sat':return decide(z.And([z.Or([z.Bool(str(abs(i)))==(i>0) for i in c]) for c in a]),True)
 if o=='fixed':
  def equations(v):return [b==((j=='T') if j in ('T','F') else v[abs(int(j))-1]==(int(j)>0)) for b,j in zip(v,a)]
  x=z.BoolVector('x',len(a));y=z.BoolVector('y',len(a));present=decide(z.And(equations(x)))
  if present is None:return None
  if not present:return True
  return decide(z.And(equations(y)+[z.Or([l!=r for l,r in zip(x,y)])]))
 raise ValueError(o)

def single(m,k,r):
 o=T[k]['op']
 if o in external:return None
 a=typecheck(o,r)
 if m=='Python':return script(o,a)
 if m=='Z3':return smt(o,a)
 if m=='router':
  import fast
  size=sum(map(len,r));plan(k,size);b=fast.solve(o,a);q=fast.replay(o,a,size)
  return b if type(b)==bool and b==q else None
 raise ValueError(m)

if __name__=='__main__':
 from bridge import controls
 from roles import L
 for k in L:
  for b,r in enumerate(controls(k)):
   for m in ('Python','Z3','router'):assert single(m,k,r)==bool(b),(k,m)
 print(len(L),'types x 2 x 3')
