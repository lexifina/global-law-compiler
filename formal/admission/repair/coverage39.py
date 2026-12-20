from itertools import combinations,product,permutations
R=(0,1,1,2);V=set(R);edges=list(permutations(sorted(V),2))
# One chapter; no chapter deletion. May delete at most k nodes.
def check(graph,k,bag):
 def route(x,y,z):return (x,z) in graph and (z,y) in graph
 gaps=[(x,y) for x,y in edges if (x,y) not in graph]
 ok=all(any(route(x,y,z) for z in V-set(D)) for i in range(k+1) for D in combinations(V,i) for x,y in gaps if x not in D and y not in D)
 enough=all(sum(route(x,y,z) for z in (R if bag else V))>k for x,y in gaps)
 return ok,enough
bad=[]
for g in product((0,1),repeat=6):
 graph=[e for e,b in zip(edges,g) if b]
 for k in range(4):
  l,r=check(graph,k,False);assert l==r
  if check(graph,k,True)!=(l,r):bad.append((g,k))
assert ((1,0,1,1,1,1),1) in bad
assert all(k==1 for _,k in bad)
# Integer-on-integer test without validity restriction
for v,t,s in product(range(21),range(21),[True,False]):
 assert (2*v>t if s else 2*v>=t)==(v>max(t-v,0) if s else v>=max(t-v,0))
print('256',len(bad),'882')
