import sys,hashlib,random,z3,itertools,collections
sys.path.insert(0,'compose')
from box import Program,Span,Var,Linear,grid
R=random.Random(47883);X=[Var('same',m,'relative day')for m in 'xyz'];S=Span('p',0,2,'It');ops=['>','<','=','>=','<='];T=collections.Counter();mx=0
print({p:hashlib.sha256(open('compose/'+p+'.py','rb').read()).hexdigest()for p in ('ir','box')})
Z={x:z3.Int(x.measure)for x in X};s=z3.Solver();s.set(timeout=200)
for i in range(1700):
 p=Program(dict(pp=[]));terms=[];a=[];b=[]
 for j in range(R.randint(2,9)):
  l=R.choice(X);o=R.choice(ops);ts=[(R.randint(-4,4),R.choice(X))for _ in range(R.randrange(6))];k=R.randrange(-25,26);u=Z[l];v=k+sum(c*Z[y]for c,y in ts)
  a.append(p.atom(S,'num',l,o,Linear(tuple(ts),k)));b.append([u>v,u<v,u==v,u>=v,u<=v][ops.index(o)])
 while len(a)>1:
  j=R.randrange(len(a)-1);n=R.randrange(5);r,t=a[j:j+2];g,h=b[j:j+2];a[j:j+2]=[[( 'and',r,t),('or',r,t),('iff',r,t),('not',('or',r,t)),('and',r,('not',t))][n]];b[j:j+2]=[[z3.And(g,h),z3.Or(g,h),g==h,z3.Not(z3.Or(g,h)),z3.And(g,z3.Not(h))][n]]
 v,k=grid(p,a,45);s.push();s.add(b[0]);w=str(s.check());s.pop();T[v,w]+=1;mx=max(mx,k);assert 'unknown'in (v,w)or v==w,(i,a,b,v,w)
print(T,mx)
for n in (0,10**320):
 try:
  p=Program(dict(pp=[]));l=X[0];print('edge',bool(n),grid(p,[p.atom(S,'num',l,'>=',Linear(((n,X[1]),),2))]))
 except Exception as e:print(type(e).__name__,str(e))
