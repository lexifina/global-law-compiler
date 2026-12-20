from raw import *
for b in ('b000','b008','b010','b072'):
 f=json.load(open('../locus/roll/'+b+'.json'));data=f['rows'];checked=obs=0
 for d in data[:2]+data[-1:]:
  p=root/d['path'];safe(p)
  if D['sig'](p)!=d['sig']:continue
  r=D['acts'](p,d);kk=set(list(r)[::7]);q=project(p,d,kk);assert q=={a:r[a] for a in kk};obs+=len(q);checked+=1
 print(b,checked,obs,flush=True)
