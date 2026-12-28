# proof-id: pf-5187befe8c97
# not-a-proof: prints stored provisions; no claim about a law
ids=['acts/1954/9-criminal-appeal-act#sec:19a', 'acts/1995/14-national-savings-fund-act#sec:5b', 'acts/1998/19-protection-of-human-rights-act#sec:4a', 'acts/2001/15-companies-act#sec:346a', 'acts/2003/35-mutual-assistance-in-criminal-and-related-matters-act#sec:6', 'acts/2004/34-bank-of-mauritius-act#sec:26', 'acts/2004/35-banking-act#sec:32a', 'acts/2008/33-employment-rights-act#sec:47']
import duckdb as d
d.execute('set threads=1');
for a,t in d.execute("select prov_id,text from 'index/mu/provisions.parquet' where prov_id in (select unnest(?))",[ids]).fetchall():
 print(a,len(t)); print(' '.join([l for l in t.splitlines() if any(w in l.lower() for w in ['criminal appeal','protection of human','national savings','employment rights','banking act','companies act','bank of mauritius act','mutual assistance'])])[:530])
print(d.sql("select act_id from 'index/ki/acts.parquet' where title ilike '%constitution%' or title ilike '%citizenship%' ").fetchall())
