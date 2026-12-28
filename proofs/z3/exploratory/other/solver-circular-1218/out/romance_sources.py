# proof-id: pf-924f1af9e5f0
# not-a-proof: prints stored provisions; no claim about a law
from compiler.provenance.store import StoreSource
from compiler.provenance.produce import place_for,record,canonical_json
import json
s=StoreSource();s.db.execute('set threads=1')
acts=[('it','normativa/legge/1992/91#art:','5 7'),('it','normativa/dpr/1993/572#art:','10 13 4 7')]
def level(i):return 'idx-fix' if 'decreto-lei' in i else 'national'
ids=[(cc,a+n) for cc,a,nums in acts for n in nums.split()];pids=[i for cc,i in ids]
cols,rows=s._query('provisions',"select unit,prov_id,provision_key from {T} where level='national' and unit in ('ki','it','gb') and prov_id in (select unnest(?))",[pids]);keys={(c,i):k for c,i,k in rows};assert len(keys)==len(ids),set(ids)-keys.keys()
s.prefetch(keys.values());s.prefetch_texts([(level(i),c,i) for c,i in ids]);places=[]
for c,i in ids:
 t=s.text(level(i),c,i);v=place_for(s,keys[c,i],level(i),c,chars=(0,len(t)),role='context',span_basis='recorded');print(i,keys[c,i],v['text_sha256']);print(' '.join(t.split()))
