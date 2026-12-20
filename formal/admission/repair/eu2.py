from itertools import product
one=[(144,189),(333,357),(501,546),(648,672)]
for rests in (one,one[:3]+[(615,639)],[(144,169),(313,360),(504,528)],[(144,168),(312,360),(504,528)]):
 assert all(0<=s<e<=672 and e-s>=24 for s,e in rests)
 gaps=[s-e for (_,e),(s,_) in zip([(0,0)]+rests,rests+[(672,672)])];assert all(0<=t<=144 for t in gaps)
 types=['R' if e-s>=45 else 'r' for s,e in rests];weeks=[[i+1 for i in range(4)if max(i*168,s)<min(i*168+168,e)]for s,e in rests];assert all(1<=len(w)<=2 for w in weeks)
 def valid(p,a):
  listed=[t for t,w in zip(types,a) if p<=w<=p+1];return len(listed)>=2 and 'R'in listed
 table={a:tuple(int(valid(p,a)) for p in (1,2,3)) for a in product(*weeks)}
 local=all(any(v)for v in zip(*table.values()));global_ok=any(all(v) for v in table.values())
 print('gaps',gaps,'strict',min(gaps)>0,'types',types,'weeks',weeks,'local',local,'global',global_ok,'witnesses',sum(all(v) for v in table.values()))
 for k,v in table.items():print(''.join(map(str,k)),''.join(map(str,v)))
