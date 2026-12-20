# proof-id: pf-c1d5086ceb66
# Differential check: art 110 points 1-7 run literally vs the exact condition s_d <= 2*E_d.
import random
K=[6,9,9,12,9,9]; S=[1,1,1,2,2,2]
def run(polls):
    # polls[p][d] = votes or None (no list)
    P=len(polls); T=sum(v for p in polls for v in p if v)
    seats=[[0]*6 for _ in range(P)]
    for d in range(6):
        for _ in range(K[d]):
            best=max(((polls[p][d]/(seats[p][d]+1), random.random(), p) for p in range(P) if polls[p][d] is not None), default=None)
            if best is None: break
            seats[best[2]][d]+=1
    elig=[p for p in range(P) if 20*sum(v or 0 for v in polls[p])>=T and T>0]
    tot=[sum(v or 0 for p2 in range(P) for v in [polls[p2][d]]) for d in range(6)]
    reg={(p,d,j):(polls[p][d]/(seats[p][d]+j))/max(tot[d],1) for p in elig for d in range(6) if polls[p][d] is not None for j in (1,2)}
    nat={p:0 for p in elig}  # next j index offset
    Kp={p:sum(seats[p]) for p in elig}
    natalive=set(elig); left=S[:]; 
    while sum(left)>0:
        if not natalive: return False
        p=max(natalive,key=lambda q:(sum(v or 0 for v in polls[q])/(Kp[q]+1+nat[q]),random.random()))
        nat[p]+=1
        cand=[k for k in reg if k[0]==p]
        k=max(cand,key=lambda k:(reg[k],random.random()))
        d=k[1]; left[d]-=1; del reg[k]
        if left[d]==0:
            for kk in [kk for kk in reg if kk[1]==d]: del reg[kk]
        for q in list(natalive):
            if not any(kk[0]==q for kk in reg): natalive.discard(q)
    return True
def cond(polls):
    P=len(polls); T=sum(v for p in polls for v in p if v)
    elig=[p for p in range(P) if 20*sum(v or 0 for v in polls[p])>=T and T>0]
    return all(S[d]<=2*sum(1 for p in elig if polls[p][d] is not None) for d in range(6))
random.seed(20); agree=0; fails=0; N=30000
for i in range(N):
    P=random.randint(1,7)
    polls=[[ (random.choice([0,random.randint(0,60000)]) if random.random()<random.choice([0.3,0.7,1.0]) else None) for d in range(6)] for _ in range(P)]
    a=run(polls); b=cond(polls); agree+= (a==b); fails+= (not a)
    if a!=b: print("DISAGREE",polls,a,b); break
print("agree",agree,"of",N,"procedure fails",fails)
