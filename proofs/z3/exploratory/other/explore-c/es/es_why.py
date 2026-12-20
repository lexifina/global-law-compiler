# proof-id: pf-249c7ff1427a
exec(open("es_alab.py").read().split("import sys")[0])
p=pop[2018]; names=[k for k in p if k not in ("Ceuta","Melilla")]; T=sum(p[k] for k in names)
for H in (353,354):
    n=H-102; q={k:p[k]*n/T for k in names}; fl=sum(int(q[k]) for k in names); r=n-fl
    o=sorted(names,key=lambda k:q[k]-int(q[k]),reverse=True)
    print(H,"remainder seats",r,"cutoff",round(q[o[r-1]]-int(q[o[r-1]]),4),"next",o[r],round(q[o[r]]-int(q[o[r]]),4),"Leon q",round(q["León"],4), "Leon pop",p["León"])
a,_=hamN(p,353); b,_=hamN(p,354); print({k:(a[k],b[k]) for k in names if a[k]!=b[k]})
