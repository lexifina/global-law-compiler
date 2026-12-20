'''Check frozen labels on a small finite cube. No Lean/solver; intervals as triples, occurrences as positions.''' 
import itertools as it, pathlib as pl,re,hashlib,collections
P=pl.Path
z=P(__file__).resolve().parent
sha=lambda path:hashlib.sha256((z/path).read_bytes()).hexdigest()
assert sha('AB55key')=='e40577a81c9f42db3c8f8ac19bfe283b8932609116a3179123b9509f2e394621'
key={int(k):v for k,v in re.findall('^(..) ([YN]) ',(z/'AB55key').read_text(),re.M)}
def streams(s=(),a=0):
 yield s
 if len(s)<3:
  for i in range(a,4):
   for j in range(i,4):
    for t in [None,0,1,2]:yield from streams(s+((i,j,t),),j)
ms=[frozenset(p for p in range(3) if b>>p&1) for b in range(8)]
U=range(-1,4);bad={};H=collections.Counter()
for n,s in enumerate(streams(),1):
 def check(k,b,*e):
  if not b:bad.setdefault(k,(s,*e))
 def I(L):return [i for i in L if all(s[i][2]>s[j][2] for j in L if j<i)]
 def Q(L,u):return next((s[i] for i in L if s[i][2]>u),None)
 L=tuple(i for i,r in enumerate(s) if r[2]!=None); K=len(L);R=I(L);qq={u:Q(L,u) for u in U}
 if K: check(8,R[-1]==max(L,key=lambda i:(s[i][2],i)))
 for i in R: check(7,any(Q(R,u)==s[i] for u in U))
 for u in U:
  assert Q(R,u)==qq[u] # antecedent 6 unreachable
  if qq[u]:
   if u+1 in U:
    A=list(map(s.__getitem__,R));j=A.index(qq[u]);check(11,(A+[None])[j+1]==qq[u+1] or qq[u]==qq[u+1],u)
   for v in U:
    if v>u and qq[v] and qq[v]!=qq[u]:check(12,qq[v][0]>qq[u][0],u,v)
 def hit(i,m):return any(s[i][0]<=p<s[i][1] for p in m)
 D={m:tuple(i for i in L if not hit(i,m)) for m in ms}
 check(3,any(not A and len(m)<=K for m,A in D.items()))
 if K==2 and all(i<j for i,j,t in s):check(15,len(set(D.values()))==4)
 for a,b in it.combinations(range(3),2):
  if len(D[frozenset([a])])==len(D[frozenset([b])])==K-1:check(16,len(D[frozenset([a,b])])==K-2,a,b)
 seen={}
 for m,A in D.items():
  check(1,all(s[i] in list(map(s.__getitem__,R)) for i in I(A)),m)
  check(4,K-len(A)<=len(m),m)
  if K and all(p>s[L[0]][1] for p in m):check(9,I(A)[0]==L[0],m)
  # 5: surviving listed indices determine complement, erased = covered
  assert set(L)-set(A)=={i for i in L if hit(i,m)}
  q={u:Q(A,u) for u in U}
  if m and set(R)<=set(A):check(10,q==qq,m)
  if q[0]==qq[0]:check(13,q==seen.setdefault(len(A),q),m)
  for u in U:
   check(2,(q[u]==None)==all(hit(i,m) for i in L if s[i][2]>u),m,u)
   if not qq[u]:check(14,not q[u],m,u)
print('streams',n,'masks',len(ms),'budgets',len(U),'false',sorted(bad));print(bad)
assert set(bad)=={i for i in key if key[i]=='N'}
for f in ('A56','B56'):
 if not (z/f).exists(): continue
 a={int(k):v for k,v in re.findall('^(..) ([YN?]) ',(z/f).read_text(),re.M)}; assert set(a)==set(key)
 print(f,sha(f),collections.Counter((v,a[k]) for k,v in key.items()))
