"""Direct smallest case: incoming edges by held rights, nonnegative counts."""
from jp_bind import load,sites,check,sha,pathlib
from itertools import combinations,permutations

def assess(fixed,weights,passive,strict=True):
 n=len(fixed);V=range(n);check(n==len(weights)==len(passive) and n>0,'population')
 check(all(len(weights[i])==n and weights[i][i]==0 for i in V),'shape')
 check(all(type(v)==int and v>=0 for vals in (fixed,*weights,passive) for v in vals),'Nat')
 total=[fixed[i]+passive[i]+sum(weights[i])for i in V];check(min(total)>0,'total')
 def op(U):
  return {i for i in V if 2*(fixed[i]+sum(weights[i][j]for j in U))>=total[i]+int(strict)}
 def cycle(U):
  return any(all(weights[p[j]][p[j-1]]>0 for j in range(len(U)))for p in permutations(U))
 def close(U):
  path=[set(U)]
  for _ in range(n+1):
   X=op(path[-1]);
   if X==path[-1]:return path
   path.append(X)
  raise ValueError('closure')
 coal=[];rings=[]
 for m in range(1,n+1):
  for U in combinations(V,m):
   if set(U)<=op(U):
    coal.append(U)
    if cycle(U):rings.append(U)
 return close([]),close(V),coal,rings
if __name__=='__main__':
 u=load();check(len(list(sites(1,u['text'])))==16,'anchors')
 W=[[0,1,1],[1,0,0],[1,0,0]]
 R=[0]*3;P=[1,0,0];V=set(range(3))
 check(assess(R,W,P)==([set()],[V],[(0,1,2)],[]),'A')
 check(assess(R,W,R)[3]==[] and assess(R,W,R,False)[3]==[(0,1),(0,2)],'ties')
 U=[[0,0,1],[1,0,0],[0,1,0]];check(assess(R,U,R)[3]==[(0,1,2)],'B')
 check(assess(R,W,[2,0,0])[1][-1]==set(),'C')
 # All off-diagonal patterns through three; check existence and minimum by cutting out impossible digraphs
 for n in range(1,4):
  V=set(range(n)); ij=[(i,j)for i in V for j in V if i!=j]; hits=[]; count=0
  for m in range(len(ij)+1):
   for edges in combinations(ij,m):
    count+=1;E=set(edges)
    if any(not any(i==a for (a,b) in E) for i in V):continue
    w=[[int((i,j)in E)for j in range(n)]for i in range(n)]
    lo,hi,coal,rings=assess([0]*n,w,[sum(r)-1 for r in w])
    check(lo==[set()] and hi==[V],'endpoints')
    if len(coal)==1 and not rings:hits.append(m)
  print(n,count,hits);check(hits==([4,4,4] if n==3 else []),'patterns')
