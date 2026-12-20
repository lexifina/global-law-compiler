"""Enumeration and certificate checks independent of SMT interpreter."""
import json,gzip,itertools,pathlib,sys

def check(e):
 if not e:raise ValueError('invariant')
def row(b,A,O,X,R,W,valid):
 n=len(A);I=set(range(n));total=[A[i]+O[i]+sum(W[i])for i in range(n)]
 check(b in (0,1)and len(O)==len(X)==len(R)==len(W)==n and all(len(L)==n for L in W))
 check(all(type(v)==int and v>=0 for L in (A,O,X,R,*W)for v in L))
 check(all(total[i]>0 and X[i]<=1 and W[i][i]==0 for i in I))
 def fires(s,i):return A[i]+sum(W[i][j] for j in s)>total[i]//2
 def update(s):return {i for i in I if fires(s,i)}
 T={i for i in I if X[i]==1};stable=[]
 for k in range(n+1):
  for s in itertools.combinations(I,k):
   if set(s)==update(s):stable.append(set(s))
 lo,hi=stable[0],stable[-1];check(all(lo<=s<=hi for s in stable))
 def close(s):
  for _ in I:s=update(s)
  return s
 check(close(set())==lo and close(I)==hi)
 def accept(i):
  if X[i]!=b:return fires(T,i)!=b
  prior={j for j in I if X[j]==b and R[j]<R[i]}
  return fires(prior if b else I-prior,i)==b
 yes=all(map(accept,I));goal=lo if b else hi
 check(not yes or T==goal)
 if valid is not None:check(yes==valid and (goal==T)==valid)
 L=[n,b]
 for i in range(n):L.extend([A[i],O[i],X[i],R[i],*W[i]])
 return ' '.join(map(str,L)),str(int(yes))+''.join(str(int(i in s)) for s in [lo,hi,hi-lo]for i in range(n))
def verify(n,b,label,m):
 def get(p):return [m[p+str(i)]for i in range(n)]
 check(len(m)==n*n+n*4)
 good=label=='exists' or label.startswith('reject_')
 return row(b,*map(get,'aoxr'),[get('w'+str(i)+'_')for i in range(n)],good)
