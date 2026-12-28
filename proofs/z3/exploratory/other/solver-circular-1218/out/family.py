# proof-id: pf-86b143c6300f
# not-a-proof: searches a few acts for cross-references; no claim about a law
import duckdb as d,re,json
d.execute('set threads=1')
g={'tt':{'chapters/82-80':'14 8 9','chapters/82-37':'4 9'},'mu':{'acts/2001/15-companies-act':'143 153 146','acts/2004/35-banking-act':'78 79','acts/1974/4-sugar-insurance-fund-act':'26 27 28'},'sz':{'acts/2009/008-companies':'170 173 172'},'bs':{'acts/1996/004-evidence':'100 107'}}
for c,acts in g.items():
 ids=[a+'#sec:'+i for a,v in acts.items() for i in v.split()];
 for a,t in d.execute(f"select prov_id,text from 'index/{c}/provisions.parquet' where prov_id in (select unnest(?))",[ids]).fetchall():
  act,n=a.split('#sec:');vals=acts[act].split();vals.remove(n);t=' '.join(t.split());
  for m in re.finditer(r'\b(?:sections?|s\.)\s+(?:'+ '|'.join(vals)+r')\b',t,re.I):print(c,act.split('/')[-1],n,t[max(m.start()-105,0):m.end()+115])
 for a,t in d.execute(f"select act_id,title from 'index/{c}/acts.parquet' where act_id in (select unnest(?))",[list(acts)]).fetchall():print(c,a,t[:80])
