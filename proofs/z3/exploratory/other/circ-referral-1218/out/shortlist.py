# proof-id: pf-2695204d57f4
# not-a-proof: lists pairs of provisions that cite each other, to choose what to read; no claim about a law
# Optional, reads only directed identifier pairs. Not needed to verify the proof.
from pathlib import Path
import duckdb
c=duckdb.connect(config={'threads':2})
for cc,acts in [('fr',['codes/code-de-l-education','codes/code-forestier-nouveau','codes/code-de-la-sante-publique']),('de',['bund/gesetze/woeigg']),('au',['judiciary-act-1903']),('nz',['acts/public/1976/property-relationships-act'])]:
    for act in acts:
        edges=set()
        for table in ['citations','reflinks']:
            p=Path(cc)/(table+'.parquet')
            if not p.exists():continue
            edges.update(c.execute(f"select src_prov_id,target_prov_id from '{p}' where starts_with(src_prov_id,?) and starts_with(target_prov_id,?)",[act+'#']*2).fetchall())
        pairs=sorted((a.split('#')[1],b.split('#')[1]) for a,b in edges if a<b and (b,a) in edges)
        print(cc,act,len(pairs),[x for x in pairs if any(v.endswith(('341-7','312-9','6156-6',':68c',':8',':16')) for v in x)][:10])
