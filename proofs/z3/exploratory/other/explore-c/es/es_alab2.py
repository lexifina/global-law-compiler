# proof-id: pf-ceb756028fdc
exec(open("es_alab.py").read().split("import sys")[0])
tot=0
for y in sorted(pop):
    p=pop[y]; st=[]
    prev,_=hamN(p,300)
    for H in range(301,401):
        cur,t=hamN(p,H)
        assert not t
        lost=[k for k in cur if cur[k]<prev[k]]
        if lost: st.append((H-1,lost))
        prev=cur
    tot+=len(st)
    near=[s for s in st if 345<=s[0]<=355]
    print(y,len(st),near)
print("total",tot)
