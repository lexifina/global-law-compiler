# proof-id: pf-db69d89befbb
from fractions import Fraction as F
# official NEC xlsx (nec.go.kr bcIdx=265654): PR votes; district winners 22nd election
V0={"DU":7567459,"FU":10395264,"JK":6874278,"GH":1025775}   # 더불어민주연합, 국민의미래, 조국혁신당, 개혁신당
D0={"DU":0,"FU":0,"JK":0,"GH":1,"DP":161,"PPP":90}          # district seats of qualifying parties (DP, PPP: 0 PR votes)
I0=2; PR=46
def alloc(V,D,I):
    T=sum(V.values()); parties=list(D)
    lk={}
    for p in parties:
        x=(F(300-I)*F(V.get(p,0),T)-D[p])/2
        r=(x+F(1,2)).__floor__()
        lk[p]=r if r>=1 else 0
    S=sum(lk.values())
    assert S>PR
    q={p:F(PR*lk[p],S) for p in parties}
    seats={p:q[p].__floor__() for p in parties}
    left=PR-sum(seats.values())
    order=sorted(parties,key=lambda p:-(q[p]-seats[p]))
    rems=[q[p]-seats[p] for p in order]
    assert left==0 or rems[left-1]!=rems[left], "lot"
    for p in order[:left]: seats[p]+=1
    return seats,lk
base,lk=alloc(V0,D0,I0); print(base,lk)
# search: party g gains delta new valid votes (or taken from a non-qualifying list): does g lose a PR seat?
import itertools
hits=[]
for g in V0:
  prev=base[g]
  for delta in range(1,400001,1 if False else 1):
    if delta%1!=0: continue
    V=dict(V0); V[g]+=delta
    s,_=alloc(V,D0,I0)
    if s[g]<base[g]: hits.append(("gain",g,delta,s)); break
    if delta>2000 and delta%97: continue
for g in V0:
  for delta in range(1,min(V0[g],400000)):
    if delta>2000 and delta%97: continue
    V=dict(V0); V[g]-=delta
    s,_=alloc(V,D0,I0)
    if s[g]>base[g]: hits.append(("loss",g,delta,s)); break
print(hits)
