# proof-id: pf-aa4c97bb2435
# not-a-proof: prints stored provisions; no claim about a law
from compiler.provenance.store import StoreSource
from compiler.provenance.produce import place_for,record,canonical_json
import json
s=StoreSource();s.db.execute('set threads=1')
acts=[('bs','subsidiary/2010/089-national-insurance-chronic-diseases-prescription-drug-fund-r','5'),('sz','subsidiary/2011/110-civil-aviation-authority-approved-maintenance-organizations','191')]
ids=[(cc,a+'#sec:'+n) for cc,a,nums in acts for n in nums.split()];pids=[i for cc,i in ids]
cols,rows=s._query('provisions',"select unit,prov_id,provision_key from {T} where level='national' and unit in ('bs','mu','sz','tt') and prov_id in (select unnest(?))",[pids]);keys={(c,i):k for c,i,k in rows};assert len(keys)==len(ids),set(ids)-keys.keys()
s.prefetch(keys.values());s.prefetch_texts([('national',c,i) for c,i in ids]);places=[]
for c,i in ids:
 t=s.text('national',c,i);print(json.dumps([i,t],ensure_ascii=False));places.append(place_for(s,keys[c,i],'national',c,chars=(0,len(t)),role='context',span_basis='recorded'))
print(canonical_json(record('z3_check','screen-entry','entry.py',None,s.release,places)).decode())
