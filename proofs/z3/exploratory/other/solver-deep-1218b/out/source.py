# proof-id: pf-86ebdba3d0a9
# not-a-proof: collects the quoted provisions from the store; no claim about a law
from compiler.provenance.store import StoreSource
from compiler.provenance.produce import place_for
import json
s=StoreSource()
ids={'bund/gesetze/'+a+'#par:'+n:c+n for c,a,ns in [('W','betrvgdv1wo','1 2 3 4 5 6 7 8 10 11 12 13 14 15 16 17 18 20 21 22 23 24 25 26 28 29 30 31 32 33 34 35 41'),('B','betrvg','1 7 8 9 11 13 14 14a 15 16 17 17a 18 21 24 25 29'),('G','bgb','187 188 193')] for n in ns.split()}
_,rows=s._query('provisions',"select prov_id,provision_key from {T} where unit='de' and level='national' and prov_id in (select unnest(?))",[list(ids)])
s.prefetch([k for i,k in rows]);s.prefetch_texts([('national','de',i) for i,k in rows]);p={}
for i,k in rows:
 t=s.text('national','de',i);p[ids[i]]=dict(text=t,place=place_for(s,k,'national','de',chars=(0,len(t)),span_basis='reader_position'))
print(json.dumps(dict(store=s.release,p=p),ensure_ascii=False))
