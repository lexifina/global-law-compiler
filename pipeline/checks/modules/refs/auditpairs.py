"""Small trial: one metadata/citation join per country. Never scans text.
Provisional candidates must be compared against the referenced edition."""
from pairs import *
from policy import ban,banned,private
from pathlib import Path
from refs import VETO
import duckdb,json,gzip,sys,collections
U={r['unit']:r for r in json.load(open('../types-text/manifest.json'))['units'] if r['part']=='national'}
d=duckdb.connect();d.execute("set threads=1;set memory_limit='3GB'")
q=lambda sql:d.execute(sql).fetchall()
stats={}
for u in sys.argv[1:]:
 r=U[u];p=Path('../formal-bulk/data')/r['path'];s=stats[u]=collections.Counter()
 if (p/'SEALED.md').exists() or not (p/'citations.parquet').exists() or r['cc'] in ('at','cl'):continue
 for n in ('acts','citations','provisions'):q(f"create or replace view {n} as select * from read_parquet('{p}/{n}.parquet')")
 acts={}
 for a,t,f,url,y,l in q('select act_id,title,corpus_path,official_url,year,language from acts'):
  scope=' '.join([a,t or '',f or ''])
  if ban.search(scope) or private.search(scope) or banned.search((url or '')+scope) or VETO.search(scope):continue
  if a.startswith(('autorita/','giurisprudenza/')):continue
  acts[a]=(y,l)
 s['acts']=len(acts)
 ids={pid for a,pid in q('select act_id,prov_id from provisions') if a in acts}
 fp=Path('../formal-bulk/extra/results')/r['batch']/r['part']/u/'facts.gz'
 if fp.exists() and u in ['gb','au','nz','ca','ie']:
  # Pair same-name definition + unit + direction. Different amounts are leads only.
  sets=collections.defaultdict(list)
  for ix,k,l,a,pid,seq,path,_,_,fs in map(json.loads,gzip.open(fp)):
   if pid not in ids or l!='en':continue
   hs=[f for f in fs if f[0]=='D']; vs=[f for f in fs if f[0]=='V']
   s['def']+=len(hs)
   for j,(_,i,e,key) in enumerate(hs):
    end=min(hs[j+1][1] if j+1<len(hs) else e+220,e+220)
    hits=[v for v in vs if v[1]>=e and v[2]<=end]
    if len(hits)!=1:continue
    _,z,b,pos,side,n,unit=hits[0];y=acts[a][0]
    if not y:continue
    sets[key,side,unit].append((pid,i,e,pos,n,y));s['d_v']+=1
  for key,xs in sets.items():
   if len(xs)>50:s['large_sets']+=1;continue
   for j,(pid,i,e,pos,n,y) in enumerate(xs):
    for pid2,i2,e2,pos2,n2,y2 in xs[:j]:
     if y==y2 or pid.split('#')[0]==pid2.split('#')[0]:continue
     s['defpairs']+=1
     print(u,pid,pid2,i,i2,key,pos,n,y,pos2,n2,y2)
