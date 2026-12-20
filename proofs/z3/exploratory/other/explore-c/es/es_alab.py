# proof-id: pf-e5a0bd1f5231
import json
from fractions import Fraction as F
exec(open("es_ham.py").read().split("A={y")[0])
def hamN(p,H):
    P={k:v for k,v in p.items() if k not in ("Ceuta","Melilla")}
    n=H-102; T=sum(P.values())
    s={k:(v*n)//T for k,v in P.items()}
    r=n-sum(s.values())
    o=sorted(P,key=lambda k:(P[k]*n)%T,reverse=True)
    tie= r>0 and r<len(o) and (P[o[r-1]]*n)%T==(P[o[r]]*n)%T
    for k in o[:r]: s[k]+=1
    return {k:v+2 for k,v in s.items()},tie
import sys
for y in [2018,2021,2010,2014,2015]:
    p=pop[y]; steps=[]; ties=[]
    prev,_=hamN(p,300)
    for H in range(301,401):
        cur,t=hamN(p,H)
        if t: ties.append(H)
        lost=[k for k in cur if cur[k]<prev[k]]
        if lost: steps.append((H-1,H,lost,[k for k in cur if cur[k]>prev[k]]))
        prev=cur
    print(y,"alabama steps:",len(steps),"ties:",ties)
    if y in (2018,): 
        for s in steps: print("  ",s)
    else:
        print("  near 350:",[s for s in steps if 340<=s[0]<=360])
