# proof-id: pf-c3f673b838e8
# not-a-proof: a random search for a counterexample to a separate conjecture about shareholdings; it found none and claims nothing
from random import Random
r=Random(23)
def closure(x,n):
 for k in range(n):
  for i in range(n):
   if x[i]>>k&1:x[i]|=x[k]
 return x
def test(a):
 n=len(a);E=[(i,j) for i in range(n) for j in range(n) if a[i][j]]
 for m in range(1<<len(E)):
  w=[[0]*n for _ in a]
  for k,(i,j) in enumerate(E):
   if not m>>k&1:w[i][j]=a[i][j]
  d=[sum(a[i])-sum(w[i]) for i in range(n)]
  x=[sum(1<<i for i in range(n) if 2*w[i][j]>100-d[i]) for j in range(n)]
  y=closure(x[:],n)
  for j in range(n):
   for i in range(n):
    if 2*sum(w[i][k] for k in range(n) if k==j or x[j]>>k&1)>100-d[i]:y[j]|=1<<i
  closure(y,n)
  if all((m>>k&1)==(y[i]>>j&1) for k,(i,j) in enumerate(E)):return True
 return False
for n in [3,4]:
 for _ in range(3000):
  a=[]
  for i in range(n):
   v=[0]*n
   for j in r.sample([k for k in range(n) if i!=k],r.randint(1,2)):v[j]=r.randint(1,(95-sum(v) if sum(v) else 90)//5)*5
   a.append(v)
  if not test(a):print(a);break
