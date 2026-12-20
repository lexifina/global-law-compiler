"""Store a reproducible pre-read queue. Scores are for ordering, NOT probabilities or verdicts.
Training = historical development flags & external bulk studies. Never rank from the verdict of the same provision.
"""
from rate import *
from functools import lru_cache
import sys
@lru_cache(50000)
def quality(f,l,p,c,ctx):
 y,n=rates.get((f,'type',''),(0,0));mu=(y+1)/(n+2)
 # Bayesian smoothing, deliberately conservative because source, language and country are correlated.
 log=lambda z:math.log(z/(1-z));b=log(mu);a=b
 for h,v,w,s in [('language',l,.55,24),('source',level(p),.55,25),('country',c,.35,25),('context',ctx,.85,15)]:
  y,n=rates.get((f,h,v),(0,0));a+=w*(log((y+s*mu)/(n+s))-b)
 return a
# Shape features can veto attractive but spurious high priors; none are reader labels.
def urgency(k,l,p,c,text,rule,z,base,w,both,size,repair,count):
 f=family(k);v=text or '';ctx=cl(f,v,rule if k!='par' else z);s=0
 if k=='seq':
  s=.037*max(0,min(120,w))+(1.35 if repair=='relabel' else 0)+both*.36+(.13 if z.isdigit() else 0)
  if not 21<=size<1800:s-=1.6
  if z in ('a','1','A','I','i','x'):s-=1.35
  if ctx in ['reset','removed','edit','scan','table']:s-=1.7
 elif k in ('gap','other'):
  key=repair or '';u=key.lower().split();lr=' '.join(u[1:3]);s=.01*max(w,0)+.75*both
  if ctx in ['table','edit']:s-=2
  if z in ('finite',):s+=3.6 if 'may' not in v.lower() else -1
  if z in ('a','an','the','as','which','for','shall','is'):s-=1.4
  if z=='be' and re.search(r'^(shall|may|must|not|to|should|will|can) (?:\w+(ed|en|able)|liable|deemed|made|given|kept|taken|paid|held|in|considered|entitled|subject|maintained|served|made|set)$',lr):s+=5
  if z=='of' and re.search(r'^(purpose[s]?|head|exercise|performance|virtue|name|meaning|copy|case|provisions?|terms|part|application|date|member|period|receipt|operation|office|notice|use) (?:the|a|an|its|any|this|that|each|such|his|her|their)$',lr):s+=4
  if z=='to' and re.search(r'^(pursuant|subject|regard|relating|accordance|relation|referred|order) ',lr):s+=4
  if z=='with' and re.search('^(accordance|connection|compliance|consultation|comply) ',lr):s+=5
  if z=='be' and not u:s+=.2
 elif k=='dup' and ctx=='function':s+=1
 elif k=='num' and rule in ['invalid date','weekday']:s+=1.5
 return ctx,round(quality(f,l,p,c,ctx)+s+base*.29,5)

def order(target,files):
 d=connect();start=now();global rates
 rates=fit();quality.cache_clear();put(target/'rates.json',[[*k,*v] for k,v in sorted(rates.items(),key=str)])
 d.execute("create temp table prev as select distinct cc,act,prov from 'ledger/sources.parquet' where part!='jud'")
 d.execute(f"""create temp table cand as select *,trim(anchor,'"') z,fp||':'||k||':'||a||':'||b||':'||anchor as tag,prev.act is not null as seen,regexp_matches(r.act,$tax${tax.pattern}$tax$) or regexp_matches(r.act,$ex${extra.pattern}$ex$) as excluded from read_parquet({files}) r left join prev using(cc,act,prov)""")
 # A tag already includes a digest of the provision and of the country and act. Keep one representative per byte-identical occurrence.
 d.execute('create temp view pull as from cand qualify row_number() over(partition by tag order by part,unit)=1')
 d.execute("""create temp table joins as
 with b as (select part,unit,document act,prov_id prov,x_tok z,score w,ctx,fix,method='formal+world' agreement from '../waves/w07/bulk/hits.parquet' where kind='duplicate' and x_tok=y_tok
 union all select part,unit,act_id,prov_id,x,score,NULL,NULL,false from '../waves/w07/bulk/b/hits_national.parquet' where x=y),
 e as (select case part when 'index' then 'national' else part end part,unit,act_id act,prov_id prov,repair z,start a,score w,ctx,key from '../waves/w08/bulk/hits.parquet' where kind='missing'),
 o as (select fp,a,z from cand where k in ('gap','other') group by all having count(distinct k)>1),
 u as (select tag,ctx,w,fix,agreement from cand join b using(part,unit,act,prov,z) where k='seq'
 union all select tag,ctx,w,key,o.fp is not null from (select * from cand where k in ('gap','other')) left join e using(part,unit,act,prov,z,a) left join o using(fp,a,z))
 select * from u qualify row_number() over(partition by tag order by w desc,fix,ctx)=1""")
 # Score every row, not just those for which the other survey has a context match.
 rows=d.execute("""select tag,k,lang,part,cc,coalesce(ctx,words),rule,z,score,coalesce(w,0),coalesce(agreement,false),b-a,fix,count from pull left join joins using(tag)""").to_arrow_reader(10000)
 sink=None
 for b in rows:
  cols=[c.to_pylist() for c in b.columns];vals=[urgency(*r) for r in zip(*cols[1:])]
  t=pa.table(dict(tag=cols[0],ctxclass=[v[0] for v in vals],priority=[v[1] for v in vals]))
  if not sink:sink=pq.ParquetWriter(target/'prior.parquet',t.schema,compression='zstd')
  sink.write_table(t)
 sink.close()
 d.execute(f"""copy (select priority,ctxclass,tag,seen,excluded,part,unit,cc,k,fp,act,prov,lang,level,rule,words,anchor,a,b,score,z,\"end\",url,
 row_number() over(partition by k,seen,excluded order by priority desc,md5(tag)) position from pull join '{target}/prior.parquet' using(tag)) to '{target}/queue.parquet' (format parquet,compression zstd)""")
 (target/'prior.parquet').unlink()
 summary=d.execute(f"select k,count(*),count(*)filter(not seen and not excluded),round(max(priority),2) from '{target}/queue.parquet' group by 1").fetchall();print(summary)
 put(target/'freeze.json',dict(asof=start,finish=now(),files=files,summary=summary,algorithm=uid([open(x).read() for x in ('order.py','rate.py')]),prior=uid((target/'rates.json').read_bytes())))
if __name__=='__main__':
 target=Path('rank')/sys.argv[1];target.mkdir(exist_ok=True);assert not (target/'freeze.json').exists()
 order(target,sorted(glob.glob('roll/b*.parquet')))
