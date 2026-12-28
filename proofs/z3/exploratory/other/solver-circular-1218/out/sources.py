# proof-id: pf-f91a2353fb84
# not-a-proof: collects the quoted provisions; no claim about a law
from compiler.provenance.store import StoreSource
from compiler.provenance.produce import place_for,record,canonical_json
import json
s=StoreSource();s.db.execute('set threads=1')
acts=[('it','normativa/legge/1992/91#art:','1 3bis 4 11 20'),('ki','constitution#sec:','25 27 28 29'),('it','normativa/decreto-legge/2025/36#art:','1'),('ki','revised-laws/cap-8a-citizenship-act#sec:','11'),('gb','ukpga/1981/61#sec:','2 14')]
acts += [('it','normativa/dpr/1993/572#art:','2 13'),('it','normativa/legge/1992/91#art:','15'),('it','normativa/legge/1995/218#art:','13 19')]
acts += [('ki','constitution#sec:','19 20 21 22 23 24 26'),('it','normativa/legge/1992/91#art:','14')]
for y,num,what,ns in [(1981,'008','citizenship','2'),(1986,'011','citizenship','3'),(1997,'001','citizenship','2 3'),(1995,'001','constitution','2 3 4'),(2013,'008','constitution','2 3')]:acts.append(('ki',f'acts/{y}/{num}-{what}-amendment-act-{y}#sec:',ns))
def level(i):return 'idx-fix' if 'decreto-lei' in i else 'national'
ids=[(cc,a+n) for cc,a,nums in acts for n in nums.split()];pids=[i for cc,i in ids]
cols,rows=s._query('provisions',"select unit,prov_id,provision_key from {T} where level='national' and unit in ('ki','it','gb') and prov_id in (select unnest(?))",[pids]);keys={(c,i):k for c,i,k in rows};assert len(keys)==len(ids),set(ids)-keys.keys()
s.prefetch(keys.values());s.prefetch_texts([(level(i),c,i) for c,i in ids]);places=[]
for c,i in ids:
 t=s.text(level(i),c,i);print(json.dumps([i,t],ensure_ascii=False));places.append(place_for(s,keys[c,i],level(i),c,chars=(0,len(t)),role='context',span_basis='recorded'))
for name in ['status','recheck']:
 print(canonical_json(record('z3_check','nationality-'+name,name+'.py',None,s.release,places)).decode())
