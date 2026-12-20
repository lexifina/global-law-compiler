from pairs import *
for i in range(2,42):
 # positive and negative differ by one fact. Simulate authoritative changes,
 # not the quality or existence of such a record in the held indexes.
 a=f'charge {i}'; b=f'charge {i+2}'; old=f'fine {i}'
 assert missing(a,b,old) and not missing(a,b,a) and not missing(a,b,b)
 assert not replay(a,b,old,2002,None,None)
 assert not replay(a,b,old,2002,2002,2010)
 assert replay(a,b,old,2002,1998,2002) and not replay(a,b,'new '+a,2002,1998,2002)
 assert not replay(a,b,old,2002,1998,2001)
 hs={i-1,i+1}; assert hole(i,hs) and not hole(i,hs|{i}) and not hole(i,hs-{i+1})
 si=f'§§ {i-1}, {i} und {i+1}'; s={str(i-1),str(i),str(i)+'a',str(i+1)}
 assert listgap(si,s)==[str(i)+'a'] and not listgap(si.replace(' und ',f', {i}a und '),s)
 assert not listgap(f'§§ {i-1} bis {i+1}',s)
 assert suspect('Penalties',f'section {i}','Short title') and not suspect('Penalties',f'section {i}','Requirement to register')
 assert not suspect('Penalties',f'section {i} of another Act','Short title')
 z=f'“enterprise” means an entity with at most {i} employees';z2=z.replace(str(i),str(i+2))
 assert diverge(z,z2) and not diverge(z,z) and not diverge(z,z2.replace('employees','members'))
 assert not diverge(z,z2.replace('at most','at least'))
print('40 paired controls each: nowhere + temporal guard, annex, nb-02 static list, nopenalty, drift; pass')
