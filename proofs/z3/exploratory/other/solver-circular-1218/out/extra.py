# proof-id: pf-32a56a83f487
# not-a-proof: prints stored provisions; no claim about a law
from compiler.provenance.store import StoreSource
from compiler.provenance.produce import place_for,record,canonical_json
import json
s=StoreSource();s.db.execute('set threads=1')
acts=[('bs','acts/1996/004-evidence','100 107'),('mu','acts/2004/35-banking-act','78 79'),('sz','acts/2009/008-companies','170 171 172 173'),('tt','chapters/82-80','8 9 14'),('mu','acts/2001/15-companies-act','143 146 153')]
ids=[(cc,a+'#sec:'+n) for cc,a,nums in acts for n in nums.split()];pids=[i for cc,i in ids]
cols,rows=s._query('provisions',"select unit,prov_id,provision_key from {T} where level='national' and unit in ('bs','mu','sz','tt') and prov_id in (select unnest(?))",[pids]);keys={(c,i):k for c,i,k in rows};assert len(keys)==len(ids),set(ids)-keys.keys()
s.prefetch(keys.values());s.prefetch_texts([('national',c,i) for c,i in ids]);places=[]
for c,i in ids:
 t=s.text('national',c,i);print(json.dumps([i,t],ensure_ascii=False));places.append(place_for(s,keys[c,i],'national',c,chars=(0,len(t)),role='context',span_basis='recorded'))
print(canonical_json(record('z3_check','screen-tests','tests.py',None,s.release,places)).decode())
