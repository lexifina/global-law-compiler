"""Seeded randomized finite oracle for the interval/enumeration script."""
from box import *
import random
r=random.Random(20261217)
x,y=vs=[Var('a',m,'days')for m in 'xy'];b=Var('a','b')
S=Span('p',0,1,'A')
N=3
assignments=list(itertools.product(range(-N,N+1),range(-N,N+1),(False,True)))

def check():
 p=Program(dict(pp=[]))
 def leaf():
  if r.random()<.2:return p.atom(S,'status',b,'=',r.choice([False,True]))
  v=r.choice(vs);ls=[(r.randint(-4,4),r.choice(vs))for _ in range(r.randrange(4))]
  return p.atom(S,'num',v,r.choice(list(OPS)),r.choice([r.choice(vs),Linear(tuple(ls),r.randint(-7,7))]))
 def rec(d):
  if d==0:return leaf()
  f=r.choice([OR,AND,IFF,NOT]);return f(*[rec(d-1)for i in range(1 if f==NOT else 2)])
 f=rec(r.randrange(1,5));fs=[p.atom(S,'num',v,o,n)for v in vs for o,n in [('<=',N),('>=',-N)]]+[f]
 value,n=grid(p,fs,600)
 oracle=any(evaluate(p,f,dict(zip([x,y,b],a))) for a in assignments)
 assert value==('sat'if oracle else 'unsat'),(p.atoms,fs,value,oracle,n)
 return value,n

if __name__=='__main__':
 vals,ns=zip(*(check() for _ in range(5000)))
 print(Counter(vals),'total steps',sum(ns),'max',max(ns))
 p=Program(dict(pp=[]));k=10**320
 for m in (-k,k):
  a=p.atom(S,'num',x,'=',Linear(((m,y),),k))
  h=p.atom(S,'num',y,'>=',k)
  u=p.atom(S,'num',x,'<' if m>0 else '>',0)
  assert grid(p,[a,h])[0]=='sat'
  assert grid(p,[a,h,u])[0]=='unsat'
  assert width((m,inf))==inf and width((-inf,m))==inf
 print('unbounded +/-10**320 OK')
