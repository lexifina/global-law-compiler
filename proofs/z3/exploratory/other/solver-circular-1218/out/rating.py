# proof-id: pf-ad3ed6992484
# not-a-proof: searches one regulation; no claim about a law
import duckdb as d,re
d.execute('set threads=1');a='subsidiary/2011/110-civil-aviation-authority-approved-maintenance-organizations'
for k,t in d.execute("select prov_id,text from 'index/sz/provisions.parquet' where starts_with(prov_id,?)",[a+'#']).fetchall():
 t=' '.join(t.split());
 if 'rating' in t.lower():print(k.split('#')[1],len(t),t[:170] if not k.endswith(':191') else t[:2700])
