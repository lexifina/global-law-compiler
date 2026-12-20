# proof-id: pf-ba0f4f1db689
exec(open("kr.py").read().split("# search")[0])
hits=[]
P=list(V0)
for a in P:
  for g in P:
    if a==g: continue
    for e in range(25,300001,25):
      if e>=V0[a]: break
      V=dict(V0); V[a]-=e; V[g]+=e
      s,_=alloc(V,D0,I0)
      if s[g]<base[g]: hits.append((a,"->",g,e,s)); break
print("transfer hits",hits)
# district changes: one district moves between holders (incl. non-qualifying holders counted in I)
H=["DP","PPP","GH","X"]   # X = a district winner not nominated by a qualifying party (I)
res=[]
for frm in H:
  for to in H:
    if frm==to: continue
    D=dict(D0); I=I0
    if frm=="X": I-=1
    else: D[frm]-=1
    if to=="X": I+=1
    else: D[to]+=1
    s,lk=alloc(V0,D,I)
    tot=lambda p,dd: s.get(p,0)+dd.get(p,0)
    res.append((frm,"->",to,{p:(s[p],lk[p]) for p in s}))
for r in res: print(r)
