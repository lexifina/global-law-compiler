"""In-memory anti-regression tests only."""
import build as b
from copy import deepcopy
rows,official=b.inputs();s,h,a,m,l=b.streams(rows);g,ans,c=b.profile(a,l)
raw={i:b.explain37.language(r)for i,r in rows.items()}
def verify(G,A,C):b.replay_tree(G,A,C,raw)
verify(g,ans,c);b.play(g,ans)
def changed(field,fn):
 z=deepcopy(field);fn(z);assert z!=field;return z
def reject(name,run):
 try:run()
 except AssertionError:print('rejected',name);return
 raise RuntimeError('not caught: '+name)
def trial(p,t):return g[p]['trials'][t]
p='E3:twin difference';tag='flip True True';i=g[p]['old'][0];assert trial(p,tag)['status']=='masked'
G=changed(g,lambda z:z[p]['trials'][tag].update(distinguishing_reps=[]));reject('hidden seller cell removed',lambda:verify(G,ans,c))
A=changed(ans,lambda z:z['loss'].update(add=(0,1,500,501)));reject('ceiling sentinel missing',lambda:b.play(g,A))
C=changed(c,lambda z:z[i]['controls'][tag].update(in_query='sat'));reject('stored mutant status reversed',lambda:verify(g,ans,C))
C=changed(c,lambda z:z[i]['controls'][tag].update(nearest=(False,False)));reject('wrong separating witness',lambda:verify(g,ans,C))
R=changed(rows,lambda z:z[i].update(claim='True True twin difference'));reject('relabelled producer case',lambda:b.streams(R))
# Plain path property test on a small independent domain, including upper<lower, one-sided, ties.
shapes=[(l,h,False)for l in range(-2,3)for h in range(-2,3)]+[(l,0,True) for l in range(-2,3)]
X=range(-5,6);n=0
for A,B in b.product(shapes,repeat=2):
 def members(t):return {x for x in X if t[0]<=x and (t[2]or x<t[1])}
 target=members(A)^members(B)
 for x in range(-4,5):
  assert b.solve(A,B,x)==min(target,key=lambda y:(abs(y-x),y),default=None);n+=1
print('brute force selector cases',n)
