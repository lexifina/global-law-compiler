"""Two independent decision procedures. True means the precise symptom, not a drafting error."""
import itertools as it,datetime,operator,math
from fractions import Fraction
from collections import Counter,deque

def ints(row):
 if not row or not all(x.isascii() and x.lstrip('-').isdigit() and len(x)<=14 and x==str(int(x)) for x in row):raise ValueError('expected canonical integers')
 return list(map(int,row))
def parts(row,k):
 assert len(row)%k==0
 return [tuple(row[i:i+k]) for i in range(0,len(row),k)]
def require(b,msg='wrong arity or domain'):
 if not b:raise ValueError(msg)

def typecheck(op,rows):
 require(isinstance(rows,list) and all(type(r)==list and r for r in rows) and 0<sum(map(len,rows))<=50000)
 require(all(isinstance(s,str) and 0<len(s)<=128 and not any(c.isspace() for c in s) and s not in (';','/') for r in rows for s in r))
 if op=='sat':
  cs=list(map(ints,rows));require(all(0<abs(i)<=1000 for c in cs for i in c));return cs
 two=op in 'omit ne weekday sum gt capacity absent sets subset gap outside clash limit floor neither both reach'.split()
 require(len(rows)==1+two);x=rows[0];y=rows[1] if two else []
 if op in ('dup','repeat','omit'):require(len(x)>=1+(op!='omit'));return x,y
 if op=='balance':require(len(x)==1 and set(x[0])<=set('()'));return x[0]
 if op in ('length','date','weekday'):
  require(len(x)==1)
  if op=='length':require(x[0].isdecimal());return x[0]
  a=x[0].split('-');require(list(map(len,a))==[4,2,2] and all(s.isdecimal() for s in a));yr,m,d=map(int,a);require(1<=yr<=9999)
  if op=='date':return yr,m,d
  datetime.date(yr,m,d);require(len(y)==1 and 0<=ints(y)[0]<=6);return yr,m,d,int(y[0])
 if op in ('ne','clash'):
  require(len(x)==len(y)==1)
  if op=='clash':require(set(x+y)<={'must','forbid'})
  return x[0],y[0]
 if op in ('absent','subset','sets'):
  if op=='absent':require(len(x)==1)
  return x,y
 if op=='fixed':
  require(len(x)<=14 and all(t in ('T','F') or 0<abs(ints([t])[0])<=len(x) for t in x));return x
 v=ints(x);w=ints(y) if y else []
 if op in ('gt','limit','floor','neither','both','capacity'):
  require(len(v)==len(w)==1)
  if op=='capacity':require(min(v+w)>=0)
  if op in ('neither','both'):require(set(v+w)<={0,1})
  return v[0],w[0]
 if op in ('short','sum','outside'):
  require(len(v)==1)
  if op=='short':require(v[0]>=0);return v[0]
  if op=='outside':require(len(w)==2 and w[0]<=w[1])
  return v[0],w
 if op=='product':require(len(v)==5 and 0<=v[3]<=500 and v[2]>0);return tuple(v)
 if op=='skip':require(len(v)>=2);return v
 if op in ('cycle','reach','overlap','empty','gap','defeat','diff'):
  k=3 if op=='diff' else 2
  if two:require(len(v)==2)
  z=w if two else v;require(len(z)%k==0);p=parts(z,k)
  if op in ('overlap','empty','gap'):require(all(a<=b for a,b in p) and (op=='gap' and v[0]<=v[1] or not two and len(p)>=2))
  if op=='defeat':require(all(b in (-1,1) for _,b in p))
  if op=='diff':require(len(z)<=3000)
  return (v,p) if two else p
 raise ValueError('reader or record required')

def primary(op,a):
 if op=='dup':return len(set(a[0]))<len(a[0])
 if op=='skip':return any(y>x+1 for x,y in it.pairwise(a))
 if op=='repeat':return any(y==x for x,y in it.pairwise(a[0]))
 if op=='omit':
  x,y=a;i=next((j for j,(l,r) in enumerate(zip(x,y)) if l!=r),len(x));return len(y)==len(x)+1 and y[i+1:]==x[i:]
 if op=='balance':
  k=0
  for c in a:
   k+=1 if c=='(' else -1
   if k<0:return True
  return k!=0
 if op in ('ne','clash'):return a[0]!=a[1]
 if op=='length':return len(a)!=4
 if op=='short':return not a
 if op=='date':
  try:datetime.date(*a);return False
  except ValueError:return True
 if op=='weekday':return datetime.date(*a[:3]).weekday()!=a[3]
 if op=='sum':return a[0]!=sum(a[1])
 if op in ('gt','limit','capacity'):return a[0]>a[1]
 if op=='floor':return a[0]<a[1]
 if op=='product':p,i,j,n,t=a;return p*Fraction(i,j)**n!=t
 if op in ('absent','sets','subset'):
  l,r=map(set,a);return bool(l-r) if op=='absent' else (l!=r if op=='sets' else not r<=l)
 if op=='gap':
  (k,h),p=a
  for i,j in sorted(p):
   if k>h:break
   if k<i:return True
   k=max(k,j+1)
  return k<=h
 if op=='empty':return max(i for i,j in a)>min(j for i,j in a)
 if op=='overlap':return any(j>=u for (i,j),(u,v) in it.pairwise(sorted(a)))
 if op=='outside':return not a[1][0]<=a[0]<=a[1][1]
 if op=='neither':return sum(a)==0
 if op=='both':return sum(a)==2
 if op=='defeat':
  top=max(a)[0];return len({sign for rank,sign in a if rank==top})>1
 if op=='sat':
  from pysat.solvers import Cadical195
  with Cadical195(bootstrap_with=a) as s:return not s.solve()
 if op=='fixed':
  count=0
  for v in it.product((False,True),repeat=len(a)):
   if all(b==({'T':True,'F':False}[t] if t in ('T','F') else v[abs(int(t))-1]^(int(t)<0)) for b,t in zip(v,a)):
    count+=1
    if count>1:return True
  return count==0
 if op=='diff':
  dist={i:0 for e in a for i in e[:2]}
  for _ in dist:
   change=False
   for i,j,w in a:
    if dist[i]>dist[j]+w:dist[i]=dist[j]+w;change=True
   if not change:return False
  return True
 if op in ('cycle','reach'):
  edges=a if op=='cycle' else a[1];adj={x:[] for e in edges for x in e};deg=Counter()
  for i,j in edges:adj[i].append(j);deg[j]+=1
  q=[i for i in adj if deg[i]==0] if op=='cycle' else [a[0][0]];seen=set()
  while q:
   i=q.pop()
   if i in seen:continue
   seen.add(i)
   for j in adj.get(i,[]):
    deg[j]-=1
    if op=='reach' or not deg[j]:q.append(j)
  return len(seen)<len(adj) if op=='cycle' else a[0][1] not in seen
 raise ValueError(op)

def check(op,a):
 if op=='dup':return any(v>1 for v in Counter(a[0]).values())
 if op=='skip':return max(map(operator.sub,a[1:],a))>=2
 if op=='repeat':return any(len(list(g))>1 for k,g in it.groupby(a[0]))
 if op=='omit':
  x,y=a;return len(y)-len(x)==1 and any(y[:i]+y[i+1:]==x for i in range(len(y)))
 if op=='balance':
  while '()' in a:a=a.replace('()','')
  return bool(a)
 if op in ('ne','clash'):return len(set(a))==2
 if op=='length':return not (a[3:4] and not a[4:])
 if op=='short':return a<1
 if op in ('date','weekday'):
  y,m,d=a[:3];days=[31,28+int(y%4==0 and (y%100!=0 or y%400==0)),31,30,31,30,31,31,30,31,30,31]
  if op=='date':return not(1<=m<=12 and 1<=d<=days[m-1])
  p=y-1;return (365*p+p//4-p//100+p//400+sum(days[:m-1])+d-1)%7!=a[3]
 if op=='sum':
  left=a[0]
  for n in reversed(a[1]):left-=n
  return left!=0
 if op in ('gt','limit','capacity','floor'):return (a[0]-a[1])*(-1 if op=='floor' else 1)>=1
 if op=='product':
  p,i,j,n,t=a
  for _ in range(n):p*=i;t*=j
  return p!=t
 if op in ('absent','sets','subset'):
  from bisect import bisect_left
  def missing(u,v):
   v=sorted(v);return any((i:=bisect_left(v,x))==len(v) or v[i]!=x for x in u)
  l,r=a;return missing(l,r) if op=='absent' else missing(r,l) or (op=='sets' and missing(l,r))
 if op=='gap':
  (lo,hi),p=a;d=Counter({lo:0})
  for i,j in p:d[i]+=1;d[j+1]-=1
  count=0
  for x in sorted(d):
   count+=d[x]
   if lo<=x<=hi and count==0:return True
  return False
 if op=='empty':return any(j<u or v<i for (i,j),(u,v) in it.combinations(a,2))
 if op=='overlap':
  count=0
  for _,x in sorted([e for i,j in a for e in ((i,1),(j+1,-1))]):
   count+=x
   if count>=2:return True
  return False
 if op=='outside':return min(a[0]-a[1][0],a[1][1]-a[0])<0
 if op=='neither':return not any(a)
 if op=='both':return all(a)
 if op=='defeat':return all(any(t==sign and not any(k>r for k,_ in a) for r,t in a) for sign in (-1,1))
 if op in ('cycle','reach'):
  import networkx as nx
  g=nx.DiGraph();g.add_edges_from(a if op=='cycle' else a[1]);
  if op=='cycle':return any(len(c)>1 for c in nx.strongly_connected_components(g)) or nx.number_of_selfloops(g)>0
  g.add_nodes_from(a[0]);return not nx.has_path(g,*a[0])
 if op in ('sat','fixed','diff'):
  import z3 as z
  s=z.SolverFor('QF_IDL') if op=='diff' else z.Solver();s.set(timeout=500)
  if op=='diff':s.add([z.Int(str(i))-z.Int(str(j))<=k for i,j,k in a])
  if op=='sat':s.add([z.Or([z.Bool(str(abs(x)))==(x>0) for x in c]) for c in a])
  if op=='fixed':
   x=z.BoolVector('x',len(a));s.add([v==((t=='T') if t in ('T','F') else x[abs(int(t))-1]==(int(t)>0)) for v,t in zip(x,a)])
  r=s.check()
  if r==z.unknown:return None
  if r==z.unsat:return True
  if op!='fixed':return False
  m=s.model();s.add(z.Or([v!=m.eval(v,model_completion=True) for v in x]));return {z.sat.r:True,z.unsat.r:False}.get(s.check().r)
 raise ValueError(op)
