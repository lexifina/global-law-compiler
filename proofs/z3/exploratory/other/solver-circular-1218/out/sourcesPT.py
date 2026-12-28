# proof-id: pf-2be1fc2b2417
# not-a-proof: collects the quoted provisions; no claim about a law
from compiler.provenance.store import StoreSource
from compiler.provenance.produce import place_for,record,canonical_json
import json
s=StoreSource();s.db.execute('set threads=1')
acts=[('it','normativa/legge/1992/91#art:','1 3bis 4 11 20'),('pt','legislacao/lei/1981/37#art:','1 11 21 27 28'),('pt','legislacao/decreto-lei/2006/237-a#art:','3 4 6 36'),('gb','ukpga/1981/61#sec:','2 14')]
def level(i):return 'idx-fix' if 'decreto-lei' in i else 'national'
ids=[(cc,a+n) for cc,a,nums in acts for n in nums.split()];pids=[i for cc,i in ids]
cols,rows=s._query('provisions',"select unit,prov_id,provision_key from {T} where level='national' and unit in ('pt','it','gb') and prov_id in (select unnest(?))",[pids]);keys={(c,i):k for c,i,k in rows};assert len(keys)==len(ids),set(ids)-keys.keys()
s.prefetch(keys.values());s.prefetch_texts([(level(i),c,i) for c,i in ids]);places=[]
for c,i in ids:
 t=s.text(level(i),c,i);print(json.dumps([i,t],ensure_ascii=False));places.append(place_for(s,keys[c,i],level(i),c,chars=(0,len(t)),role='context',span_basis='recorded'))
for name in ['status','recheck']:
 print(canonical_json(record('z3_check','nationality-'+name,name+'.py',None,s.release,places)).decode())
