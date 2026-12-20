"""Two-world partial information obstruction. Full event lists, no latest day assumption.
Write three questions as checks on one claim, not separate items. Symmetry W0 can't wait.
"""
from ca_bind import size,check
from dual import z,Pair,Path
n,w=size()

def setup(n,w,h):
 d=z.Int('d');symbols=[d]
 def row(tag):
  L=[z.Int(tag+str(j)) for j in range(n)];symbols.extend(L);return L
 a,b,x,y=[row(t)for t in 'abxy'];D={}
 for t,r in zip('abxy',[a,b,x,y]):
  D[t+'dates']=z.And(r[0]>=1,*[p<q for p,q in zip(r,r[1:])])
 for t,r,s in [('L',a,x),('R',b,y)]:
  D[t+'see']=z.And(*[z.Or(l==v,z.And(l>d+h,v>d+h))for l,v in zip(r,s)])
 D['day']=d>=1
 def pair(i,j):return z.And(i<j+w,j<i+w)
 def hits(r,s):return z.Or(*[pair(i,j)for i in r for j in s])
 D['feasible0']=hits(a,b);D['feasible1']=hits(x,y)
 D['noWait0']=z.And(*[z.Or(i<=d,j<=d,z.Not(pair(i,j)))for i in a for j in b])
 # No fully chosen pair shared. No shared prefix containing only one commitment.
 D['noBoth']=z.And(*[z.Or(i>d,j>d,z.Not(pair(i,j)))for i in a for j in b])
 for t,r,s,k,v in [('L',a,b,x,y),('R',b,a,y,x)]:
  def finish(i,r):return z.Or(*[z.And(j>d,pair(i,j))for j in r])
  D[t+'prefix']=z.And(*[z.Or(i>d,z.Not(finish(i,s)),z.Not(finish(j,v)))for i,j in zip(r,k)])
 return Pair(symbols),D,[a,b,x,y],d

def read(m,n,w,h):
 d=m['d'];a,b,x,y=[[m[t+str(j)]for j in range(n)] for t in 'abxy']
 cut=lambda r:tuple(i for i in r if i<=d+h)
 for p,q in [(a,x),(b,y)]:
  check(p==sorted(set(p)) and q==sorted(set(q)) and min(p+q)>0 and cut(p)==cut(q),'calendar')
 def safe(p,q):
  return {(i if i<=d else None,j if j<=d else None) for i in p for j in q if set(range(i+1,i+w+1)) & set(range(j+1,j+w+1))}
 S=safe(a,b);T=safe(x,y);check(S and T and not(S&T)and(None,None)not in S,'prefix');return max(a+b+x+y),len(set(a+b+x+y))

if __name__=='__main__':
 import sys
 name=sys.argv[1];N,W,H={'pos':(n,w,w-1),'fork':(n,w,w-2),'short':(n,w,w-2),'small':(3,3,1),'smallP':(3,3,2)}[name]
 obj,D,rs,d=setup(N,W,H);cs=list(D.values())
 if name in ('short','fork'):cs.extend(r[-1]<=2*n+2*w-(4 if name=='short' else 3) for r in rs)
 m=obj.run(name,cs,'sat'if name in ('fork','small')else 'unsat')
 if m:print(read(m,N,W,H),m)
 obj.save('ca-'+name+'.gz',params=[N,W,H],labels=list(D))
 f=Path('ca-'+name+'.gz.new');f.rename(f.with_suffix(''))
