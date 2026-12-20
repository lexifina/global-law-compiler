# proof-id: pf-56e0c259cf7c
import json, sys
from fractions import Fraction as F
d=json.load(open("ine2852.json"))
pop={}
for s in d:
    n=s["Nombre"]
    if ". Total. Total habitantes" not in n or n.startswith("Total Nacional"): continue
    prov=n.split(". Total.")[0]
    for x in s["Data"]:
        pop.setdefault(x["Anyo"],{})[prov]=int(round(x["Valor"]))
def ham(p):
    P={k:v for k,v in p.items() if k not in ("Ceuta","Melilla")}
    T=sum(P.values()); 
    q={k:F(v*248,T) for k,v in P.items()}
    s={k:int(q[k]) for k in P}
    r=248-sum(s.values())
    order=sorted(P,key=lambda k:q[k]-s[k],reverse=True)
    # tie check
    rem=[q[k]-s[k] for k in order]
    tie = rem[r-1]==rem[r]
    for k in order[:r]: s[k]+=1
    return {k:v+2 for k,v in s.items()}, tie
A={y:ham(pop[y]) for y in sorted(pop)}
for y in sorted(A):
    print(y, "tie" if A[y][1] else "", {k:v for k,v in A[y][0].items() if k in ("Madrid","Barcelona","Valencia/València","Badajoz","Málaga","Cádiz","Alicante/Alacant","Asturias","León","Murcia")})
def paradox(y1,y2):
    a,b=A[y1][0],A[y2][0]; out=[]
    for i in a:
        for j in a:
            if i==j: continue
            gi=F(pop[y2][i],pop[y1][i]); gj=F(pop[y2][j],pop[y1][j])
            if gi>gj and b[i]<a[i] and b[j]>a[j]:
                out.append((i,j,float(gi-1)*100,float(gj-1)*100))
    return out
ys=sorted(pop)
print("consecutive years:")
for y1,y2 in zip(ys,ys[1:]):
    p=paradox(y1,y2)
    if p: print(y1,y2,p)
print("election snapshots:")
E=[2003,2007,2010,2014,2015,2018]
for y1,y2 in zip(E,E[1:]):
    print(y1,y2,paradox(y1,y2), {k:(A[y1][0][k],A[y2][0][k]) for k in A[y1][0] if A[y1][0][k]!=A[y2][0][k]})
