"""Combine discovery sources without transferring verdicts by fuzzy matching.
Output an evidence / finding join, one row per run-hit, preserving ambiguous pairs.
"""
from common import *
import pyarrow as pa,pyarrow.parquet as pq,duckdb
from receive import label,reg
from imports import alias,script8
from math import sqrt

def norm(s):return ' '.join(s.lower().split())
def known(d):
 short=script8()
 reviews={x['id']:x for x in lines(W/'w07/bulk/findings.jsonl')}
 study={f"07-{r['id']}":r for r in lines(W/'w07/readings.jsonl')}
 coordinates={}
 src=W/'w07/bulk/hits.parquet'
 if src.exists():
  coordinates={r[0]:r[1:] for r in d.execute(f"select id,country,part,unit,document,prov_id,x_tok,y_tok from '{src}' where id in (select unnest(?))",[list(reviews)]).fetchall()}
 near=W/'w08/bulk/hits.parquet'
 neighbors=C.defaultdict(list)
 if near.exists():
  for c,a,i,w in d.execute(f"select cc,act_id,prov_id,word from '{near}' where method='dup-before-ref'").fetchall():neighbors[c,a,i].append(w)
 rows=[]
 for x in pq.read_table('ledger/sources.parquet',use_threads=False).to_pylist():
  m=x['kind'];w=x['why'] or '';s=x['origin'];a=None;p=x['part'];u=x['unit'];c=x['cc'];act=x['act'];prov=x['prov'];f=x['file']
  if x.get('coordinate'):
   point=json.loads(x['coordinate'])
   # Distinct studies with locations outside the ten detectors' mark vocabulary.
   if point[0] in ('translation','change') and x['wave'] in (13,14):continue
   p,u,act,prov,a=point
  elif p=='bulk' and s in short:
   b=short[s]
   if b['prov']!=prov or b['cc']!=c:continue
   a='d:'+uid(b['unit'].lower());p=b['part'];u=c
   if p=='index':p='national'
   # Shortlist uses unit for the token, not for the index unit. Resolve non-national entries only if unambiguous.
   if p!='national':u=None
  elif p=='bulk' and s.startswith('s8b-n'):
   tokens=[t.lower() for t in neighbors[c,act,prov] if t and re.search(r'(?<!\w)'+re.escape(t)+r'\s+'+re.escape(t)+r'(?!\w)',x['words'] or '',re.I)]
   if len(tokens)!=1:continue
   a='d:'+uid(tokens[0]);p='national';u=c
  elif p=='bulk' and s in coordinates:
   cc,p,u,act,prov,b,e=coordinates[s]
   if c!=cc:continue
   a='s:'+b+'>'+e
  elif p=='bulk':
   b=reviews.get(s,{})
   if b.get('x') is None:continue
   a='s:'+str(b['x'])+'>'+str(b['y']);p='national';u=c
  elif p=='research':
   b=study.get(s)
   if not b:continue
   z=b['doc'];p=z['part'];u=z['unit'];c=z['cc'];act=z['act_id'];prov=z['prov_id'];a='s:'+str(b['label'])+'>'+str(b['label'])
  elif p=='jud':continue
  elif m=='List numbering' and w.endswith(')'):
   l=w.split('(')[-1][:-1];a='s:'+l+'>'+l
  elif m=='Repeated word' and w.startswith("'"):a='d:'+uid(w[1:].split()[0].lower())
  elif m=='Numbers and dates' and w.startswith("'") and "':" in w:a='n:'+norm(w[1:w.index("':")])
  elif m=='Punctuation':a='p:(' if 'opened and never closed' in w else 'p:)' if 'closed that was never opened' in w else None
  elif m=='Dead references' and str(x['target']).startswith('CELEX '):a='e:'+x['target'][6:]
  if a:rows.append(dict(part=p,unit=u,act=act,prov=prov,mark=a,key=x['key']))
 t=pa.Table.from_pylist(rows);d.register('ar',t)
 d.execute('''create temp table old as select distinct * from ar where unit is not null union
 select p.part,min(r.unit),p.act,p.prov,p.mark,p.key from (from ar where unit is null) p join raw r using(part,act,prov,mark) group by p.part,p.act,p.prov,p.mark,p.key having count(distinct r.unit)=1''')

def fullsql(path):
 k='k';names=' '.join(f"when '{k}' then '{v['name']}'" for k,v in reg.items());ms=' '.join(f"when '{k}' then '{v['method'][0]}'" for k,v in reg.items())
 return fr"""select 'pass' as channel,part,unit,cc,level,lang,act,prov,k,case k {names} end as kind,case k {ms} end as method,
 case k when 'seq' then 's:'||z||'>'||z when 'eu' then 'e:'||z when 'dup' then 'd:'||z when 'num' then 'n:'||regexp_replace(trim(lower(words)),'\s+',' ','g') when 'par' then 'p:'||z when 'gap' then 'w:'||z when 'other' then 'w:'||z else k||':'||z end as mark,
 fp||':'||a||':'||b as pos,words,url,rule,score,version from (select *,trim(anchor,'"') z from '{path}')"""

def bulk7(path):
 return f"""select 'bulk7' as channel,part,unit,cc,level,lang,act_id act,prov_id prov,'b7' k,'List numbering' as kind,
 case method when 'formal' then 'script' when 'world' then 'comparison' end method,'s:'||x||'>'||y as mark,style||':'||x||'>'||y as pos, x||' … '||y as words,url,kind as rule,score,'7' as version, regexp_matches(coalesce(title,''),$tax${tax.pattern}$tax$) ex from '{path}'"""
def area7(path):
 return f"""select 'bulk7' as channel,part,unit,country cc,level,language lang,document act,prov_id prov,'b7' k,'List numbering' as kind,
 case method when 'formal' then 'script' when 'world' then 'comparison' when 'formal+world' then 'script+comparison' end method,'s:'||x_tok||'>'||y_tok as mark,id as pos,x_tok||' … '||y_tok as words,url,kind as rule,score,'7' as version, regexp_matches(coalesce(title,''),$tax${tax.pattern}$tax$) ex from '{path}'"""
def bulk8(path):
 return f"""select 'bulk8' as channel,case part when 'index' then 'national' when 'b' then 'national' else part end part,unit,cc,level,lang,act_id act,prov_id prov,'b8' k,case kind when 'extra' then 'Repeated word' else 'Wording' end as kind,
 case method when 'dup-before-ref' then 'script' when 'tree' then 'tree' when 'parallel' then 'tree' when 'world' then 'comparison' end method,case kind when 'extra' then 'd:'||left(sha256(lower(word)),28) when 'wrong' then 'w:finite' when 'spelling' then 'rewrite:'||lower(word)||':'||lower(repair) else 'w:'||lower(repair) end as mark,
 case when kind='extra' and start is not null and length(word)>0 and
 lower(substr(ctx,least(start,90)+1,length(word)))=lower(word) then
 case when start>length(word) and lower(substr(ctx,least(start,90)-length(word),2*length(word)+1))=lower(word||' '||word)
 and lower(substr(ctx,least(start,90)+1,2*length(word)+1))!=lower(word||' '||word)
 then 'pair:'||(start-length(word)-1)::varchar
 when lower(substr(ctx,least(start,90)+1,2*length(word)+1))=lower(word||' '||word) then 'pair:'||start::varchar
 else ctxhash||':'||start::varchar end
 else ctxhash||':'||coalesce(start::varchar,method) end as pos, case when kind='missing' then repair end as words,url,kind as rule,score,'8' as version, regexp_matches(coalesce(title,''),$tax${tax.pattern}$tax$) ex from '{path}' where method!='dup-scripts'"""
# Additional holdback for fiscally named acts after unescaping identifiers. No extra labels inferred from bodies.
extra=re.compile(r'(?i)loi[-_ ]+(?:de[-_ ]+)?finances|budget[-_ ]+act|income[-_ ]+tax|vat[-_ ]+act|finanza|tributos|tributos|levies|accise|registratierechten|einfuhr|\biva\b|\bvat\b|\bgst\b|(?:^|[/_-])tax(?:$|[/_-])')
def prepare(d,f,q,cache=None):
 out=Path('ledger/units')/(('area7_' if q==area7 else '')+f.parent.name+'_'+f.stem+'.parquet')
 if cache and cache.unit(f,out):return str(out)
 if not (cache and cache.old) and out.exists() and out.stat().st_mtime>max(f.stat().st_mtime,Path(__file__).stat().st_mtime):return str(out)
 d.execute('create or replace temp table f as '+q(str(f)))
 assert not d.execute('select count(*) from f where method is null or mark is null or pos is null').fetchone()[0],str(f)
 drop=[(v,) for (v,) in d.execute('select distinct act from f').fetchall() if extra.search(v) or tax.search(v)]
 d.execute('create or replace temp table exclusions(act varchar)')
 if drop:d.register('excluded',pa.Table.from_pylist([{'act':v} for v, in drop]));d.execute('insert into exclusions select * from excluded')
 hasex='ex' in [c[0] for c in d.execute('describe f').fetchall()]
 title='or ex' if hasex else ''
 proj='exclude(ex)' if hasex else ''
 # Preserve location and source even for matches from multiple engines, or the same bytes in different units.
 d.execute(f"""copy (select f.* {proj},exclusions.act is not null {title} excluded,md5(concat_ws('|',channel,cc,act,prov,kind,mark,pos)) obs from f left join exclusions using(act)) to '{out}.tmp' (format parquet,compression zstd)""");os.replace(str(out)+'.tmp',out);return str(out)

def dup8(d,cache=None):
 f=W/'w08/bulk/b/dupscan.jsonl'
 rows=[]
 if f.exists():data=lines(f)
 else:
  import gzip
  f=Path(str(f)+'.gz');data=map(json.loads,gzip.open(f,'rt'))
 for x in data:
  k=x['unit'];a=x['act'];c=x['cc'];p=x['prov'];l=x['lang'];t=x['title'] or ''
  if not k:continue
  rows.append(dict(part='national',unit=c,cc=c,act=a,prov=p,url=x.get('url') or '',mark='d:'+uid(k.lower()),pos=uid(x['ctx']),lang=l,ex=bool(tax.search(t))))
 d.register('dup8rows',pa.Table.from_pylist(rows))
 return prepare(d,f,lambda path: "select 'dup8' as channel,part,unit,cc,NULL::varchar as level,lang,act,prov,'d8' as k,'Repeated word' as kind,'script' as method,mark,pos,NULL::varchar as words,url,'extra' as rule,NULL::integer as score,'8' as version,ex from dup8rows",cache)

def connect():
 d=duckdb.connect(config={'threads':2,'memory_limit':'2400MB','preserve_insertion_order':'false','temp_directory':'ledger/spill'});Path('ledger/units').mkdir(exist_ok=True)
 return d

def evidence(d,cache=None):
 files=[prepare(d,f,fullsql,cache) for f in sorted(Path('roll').glob('b*.parquet'))]
 for f,q in [(W/'w07/bulk/hits.parquet',area7),(W/'w07/bulk/b/hits_national.parquet',bulk7),(W/'w08/bulk/hits.parquet',bulk8)]:
  if f.exists():files.append(prepare(d,f,q,cache))
 files.append(dup8(d,cache))
 assert len(files)==len(set(files))
 d.execute(f"create temp view raw as from read_parquet({files})")
 if cache and cache.aligned(d,files):return
 if not cache:known(d)
 # Cross-source joins require a unique matching diagnostic within the provision in EACH source.
 d.execute("""create temp table match as with
 u as (select channel,part,unit,act,prov,mark,min(obs) obs,count(distinct obs) n from raw where not excluded group by all),
 z as (select part,unit,act,prov,mark,bool_and(n=1) ok,min(obs) leader,count(*) nc from u group by all),
 b as (select part,unit,act,prov,mark,count(*) nold,max(key) prior from old group by all)
 select part,unit,act,prov,mark,ok and coalesce(nold,0)<=1 as safe,case when ok and nold=1 then prior end legacy,case when ok then leader end leader,nold from z left join b using(part,unit,act,prov,mark) where nc>1 or nold>0""")
 # Repeated printings across units can have a different provision attached to one matching copy.
 # Keep only a single inherited key and never bridge conflicting verdicts.
 d.execute("""create temp table bridge as select obs,case when count(distinct legacy)=1 then min(legacy) end legacy,
 min(leader) leader, bool_or(not safe) or count(distinct legacy)>1 ambiguous from raw join match using(part,unit,act,prov,mark) where not excluded group by obs""")
 d.execute("""copy (select r.channel,r.part,r.unit,r.k,r.obs,r.method,r.act,r.prov,r.mark,r.pos,case when excluded or b.ambiguous then 'r:'||r.obs else coalesce(b.legacy,'r:'||b.leader,'r:'||r.obs) end as key,coalesce(b.ambiguous,false) ambiguous,excluded from raw r left join bridge b using(obs)) to 'ledger/links.tmp' (format parquet, compression zstd)""");os.replace('ledger/links.tmp','ledger/links.parquet')
 d.execute("create temp view links as from 'ledger/links.parquet'")
 # Publish combined ledger as a view in the reader, with materialized compact grouping for summaries.
 d.execute("""copy (select key,any_value(part) part,any_value(unit) unit,any_value(act) act,any_value(prov) prov,any_value(mark) mark,
 list_sort(list_distinct(flatten(list(distinct string_split(method,'+'))))) found,min(channel) primary_source,case when count(distinct method)=1 and not contains(min(method),'+') then min(method) end sole_method,count(*) n,bool_and(excluded) excluded,bool_or(ambiguous) ambiguous from links group by key) to 'ledger/sets.tmp' (format parquet,compression zstd)""");os.replace('ledger/sets.tmp','ledger/sets.parquet')
 put('ledger/raw.json',files)
if __name__=='__main__':
 d=connect();evidence(d)
 print(d.execute("select channel,count(*),count(distinct key),count(distinct key) filter (not starts_with(key,'r:')),countif(ambiguous),countif(excluded) from links group by 1").fetchall())
