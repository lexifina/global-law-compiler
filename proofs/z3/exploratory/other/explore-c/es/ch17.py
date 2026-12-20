# proof-id: pf-07f86d60cfe9
import json
from fractions import Fraction as F
d=json.load(open("ch_pop.json"))
pop={}
for r in d["data"]:
    y,k=r["key"][0],r["key"][1]; pop.setdefault(int(y),{})[k]=int(r["values"][0])
def art17(p, N=200):
    seats={}; rem=dict(p); n=N
    while True:
        tot=sum(rem.values())
        vz=tot//n+1 if tot%n else tot//n   # naechsthoehere ganze Zahl (see note)
        vz=tot//n+1
        small=[k for k in rem if rem[k]<vz]
        if not small: break
        for k in small: seats[k]=1; del rem[k]; n-=1
    for k in rem: seats[k]=rem[k]//vz
    left=N-sum(seats.values())
    r=sorted(rem,key=lambda k:rem[k]%vz,reverse=True)
    tie=left<len(r) and rem[r[left-1]]%vz==rem[r[left]]%vz
    for k in r[:left]: seats[k]+=1
    return seats,vz,tie
A={y:art17(pop[y]) for y in sorted(pop)}
for y in sorted(A):
    s,vz,t=A[y]; print(y,vz,"TIE" if t else "",{k:s[k] for k in ["ZH","BE","VD","AG","GE","TI","BS","LU","VS","SG","FR","NE","SZ","ZG","SO","TG","BL","GR"]})
def paradox(y1,y2):
    a,b=A[y1][0],A[y2][0]; out=[]
    for i in a:
        for j in a:
            if i!=j and F(pop[y2][i],pop[y1][i])>F(pop[y2][j],pop[y1][j]) and b[i]<a[i] and b[j]>a[j]:
                out.append((i,j,round((pop[y2][i]/pop[y1][i]-1)*100,3),round((pop[y2][j]/pop[y1][j]-1)*100,3)))
    return out
ys=sorted(pop)
for y1 in ys:
    for y2 in ys:
        if y2>y1:
            p=paradox(y1,y2)
            if p: print("PARADOX",y1,y2,p)
