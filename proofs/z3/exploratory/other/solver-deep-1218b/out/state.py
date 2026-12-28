# proof-id: pf-ef800ba28808
# not-a-proof: collects one quoted provision from the store; no claim about a law
from compiler.provenance.store import StoreSource
from compiler.provenance.produce import place_for
import json
s=StoreSource();i='bayftg#art:1'
_,[(k,)]=s._query('provisions',"select provision_key from {T} where unit='de-by' and level='sub' and prov_id=?",[i]);s.prefetch([k]);s.prefetch_texts([('sub','de-by',i)])
t=s.text('sub','de-by',i);print(json.dumps(dict(store=s.release,p={'F1':dict(text=t,place=place_for(s,k,'sub','de-by',chars=(0,len(t)),span_basis='reader_position'))}),ensure_ascii=False))
