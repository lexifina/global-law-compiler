from logic import primary,check

def split(clauses):
 parent={abs(x):abs(x) for row in clauses for x in row}
 def root(v):
  v=abs(v)
  while parent[v]!=v:parent[v]=parent[parent[v]];v=parent[v]
  return v
 for row in clauses:
  for x in row[1:]:parent[root(x)]=root(row[0])
 parts={}
 for row in clauses:parts.setdefault(root(row[0]),[]).append(row)
 return list(parts.values())

def classify(a):
 # following one dependency per variable, constants anchor trees; sign product determines each cycle
 done=set();cycles=0
 for i in range(len(a)):
  v=i;path={};s=1
  while v not in done and a[v] not in ('T','F'):
   if v in path:
    if path[v]!=s:return 0
    cycles+=1;break
   path[v]=s;k=int(a[v]);v=abs(k)-1;s*=1 if k>0 else -1
  done.update(path)
 return 2**cycles

def solve(op,a):
 if op=='sat':return any(primary('sat',part) for part in split(a))
 if op=='fixed':return classify(a)!=1
 return primary(op,a)
def replay(op,a,n):
 if op=='empty' and n>256:
  left=min(a,key=lambda e:e[1]);right=max(a);return left[1]<right[0]
 if op=='omit' and n>512:
  x,y=a;it=reversed(y);return len(y)==len(x)+1 and all(t in it for t in reversed(x))
 if op=='defeat' and n>128:
  z={}
  for r,s in a:z[s]=max(r,z.get(s,r))
  return len(z)==2 and z[-1]==z[1]
 return check(op,a)
