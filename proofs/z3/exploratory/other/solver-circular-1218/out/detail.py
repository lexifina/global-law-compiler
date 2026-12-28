# proof-id: pf-a476a18d8623
# not-a-proof: prints stored provisions; no claim about a law
import duckdb as d
d.execute('set threads=1')
for c,a,ns in [('mu','acts/1974/4-sugar-insurance-fund-act','28'),('mu','acts/2004/35-banking-act','79'),('sz','acts/2009/008-companies','170 171 172 173')]:
 for i,t in d.execute(f"select prov_id,text from 'index/{c}/provisions.parquet' where prov_id in (select unnest(?))",[[a+'#sec:'+n for n in ns.split()]]).fetchall():print(i,' '.join(t.split())[:1750])
