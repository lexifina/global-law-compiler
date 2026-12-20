"""Whole-act release boundary for private conditional outputs. No source mutations."""
import run1 as core
from run1 import *
import pyarrow.compute as pc
from urllib.parse import unquote
pa.set_cpu_count(1);pa.set_io_thread_count(1)
REV='p2'
# Fail closed on the two problematic families (including mirrors).
BLOCK={'dj','tg'}
# Conservative additional checks over URLs, title, identifier AND every provision.
RX=r'''(?:\b(?:m|mm|mme|mmes|mlle|mlles|mr|mrs|ms|me|dr|prof|sr|sra|sg|shri|sri|shrimati|smt|kumari|don|doña|dña|monsieur|madame|mademoiselle|messieurs|sieur|dame|veuve|lord|herrn|frau|paní|señora)\b|individual(?:s|e|i)?\b|individuel|individua[lł]|pension|privé[e]?\s+de|cédul|diplom[âa]t|résidan|demeurant|magistrat|personnalis|bour(sier|sière)|rembours|récompens|révocati|affectation|citoyenn|agent contractuel|promotion |naturali|décoration|retraité|retraites|mise[ -]à[ -]la[ -]retraite|inscription au tableau|médaille|détach(e|é)|mutation|carrière|avancement|radiation|réintégr|attribution d.une parcelle|patronyme|recrutement|congé|rend hommage|presented to|family name|date of birth|registered owner|passaporte|pasaporte|national id|identidad|fallecid|condecora|indeniza|condecor|licenciement|aposentad|personnel file|military service|forename|naciment|por fallecimiento|concesión de la nacionalidad|homenaj|renonciation|citizen of|ressortissant|avec effet individuel|wohnhaft|ehrenbürger|personalien|eingebürgert|občanství|odznaczeń|гражданство|наград|о присвоении|помилован|призначення|орден|授予|表扬|批准逮捕|任免|定居|追贈|招录|籍貫|更名|遺族|공로|임명|تعيين|الجنسية|تجنيس|الترقية|श्री|binte |/personal/|/privates?/|/names?/|baptism|nascido|nacida|[0-9]{3}-[0-9]{2}-[0-9]{4})'''
# Already screened at ingestion by run1.name, extra, identity, exclude on text and full inventory policy.
# RE2 (columnar) for speed; avoid unbounded term across unrelated page in tax stem.
rx='(?i)(?:'+'|'.join(s.replace('(?i)','').replace('štev.*davek','davek') for s in [trees.private.pattern,trees.tax.pattern,RX])+')'
private=re.compile(rx)
def metaok(s):
 s=unquote(s).replace('_',' ').replace('-',' ')
 return not any(rx.search(s) for rx in (bar,trees.exclude,trees.identity,extra,name,private))

def allowed(p,want):
 # Only revisit sources actually backing stored fields. Exact indexed complete act, no printed records.
 good=set()
 for r in trees.get(p/'acts.parquet','act_id title corpus_path official_url',want):
  if metaok(' '.join(str(x or '') for x in r.values())):good.add(r['act_id'])
 if not good:return good
 counts={r['act_id']:r['provisions'] for r in trees.get(p/'levels.parquet','act_id provisions',good)}
 good.intersection_update(counts);seen=collections.Counter();f=pq.ParquetFile(p/'provisions.parquet');sel=pa.array(sorted(good))
 if not good:return good
 for j,b in enumerate(f.iter_batches(batch_size=8192,columns=['act_id','text','label_raw'],use_threads=False)):
  if j%4==0:core.ready()
  b=b.filter(pc.is_in(b.column(0),value_set=sel))
  if not len(b):continue
  ids=b.column(0);seen.update(ids.to_pylist())
  for col in (1,2):
   fails=pc.match_substring_regex(b.column(col),pattern=rx)
   good.difference_update(pc.filter(ids,fails).to_pylist())
 return {a for a in good if counts[a]==seen[a]}

def sanitize(root,d,ok):
 done=d/'done.json';m=json.loads(done.read_text());assert d.name==m['sig']+'-'+digest(m['path'])[:12]
 if m.get('release')==REV:return
 dst=d/'rules.parquet';tmp=d/'rules.new';w=Sink(tmp);c=collections.Counter();seen=set();n=0
 if tmp.exists():tmp.unlink()
 if dst.exists():
  for b in pq.ParquetFile(dst).iter_batches(batch_size=1024,use_threads=False):
   for r in b.to_pylist():
    a,k,op,st=[r[q] for q in ['act','kind','op','status']]
    if a not in ok:n+=1;continue
    u=json.loads(r['payload']);w.put(a,k,op,st,u)
    if k=='rule':c['typed']+=1;c['typed_'+st]+=1
    elif k!='join':
     c[st]+=1;c['kind_'+k]+=1
     if u.get('tag'):c[u['tag']]+=1
     for l in u['links']:seen.add((a,l[0]))
 w.close();c['asked_provisions']=len(seen)
 if tmp.exists():os.replace(tmp,dst)
 elif dst.exists():dst.unlink()
 # Minimise even fallback metadata. All identities hashed, no excerpts, filtered acts removed incl unasked.
 f=d/'tree_faults.jsonl.gz';t=d/'faults.new';nf=0
 if f.exists():
  with gzip.open(f,'rt') as inp,gzip.open(t,'wt',compresslevel=2) as out:
   for line in inp:
    z=json.loads(line)
    if 'act_sha' in z:out.write(line);c['fallback']+=1;continue
    if z['act'] not in ok:nf+=1;continue
    z['act_sha']=digest(z.pop('act'));z['prov_sha']=digest(z.pop('provision'));out.write(dump(z)+'\n');c['fallback']+=1
  os.replace(t,f)
 m.update(release=REV,counts=c,scan={k:v for k,v in m['counts'].items() if k in 'inventory policy_or_metadata body_screen partial duplicate screened seconds'.split()},removed=n,removed_fallback=nf)
 t=d/'done.new';t.write_text(dump(m));os.replace(t,done)
def clean(roots,shard=0,nshard=1,subset=None):
 by=collections.defaultdict(list);n=collections.Counter();start=time.time()
 for root in roots:
  for done in Path(root).glob('*/done.json'):
   d=done.parent
   if d.name.endswith('pending') or int(d.name[-6:],16)%nshard!=shard:continue
   m=json.loads(done.read_text());cc=m['cc'];n['total']+=1
   if m.get('release')==REV:continue
   if subset and cc not in subset:continue
   by[(cc,m['path'],m['sig'])].append((root,d))
 print('shard',shard,'paths',len(by),flush=True)
 for j,((cc,h,signature),batch) in enumerate(sorted(by.items(),key=lambda v:(v[0][0] not in BLOCK,v[0][0]!='ga',not v[0][1].startswith('index/'),len(v[0][1])))):
  if j%32==0:core.ready()
  want=set();ok=set()
  if cc not in BLOCK:
   for root,d in batch:
    f=d/'rules.parquet'
    if f.exists():
     for b in pq.ParquetFile(f).iter_batches(columns=['act'],use_threads=False):want.update(b.column(0).unique().to_pylist())
   if want:
    p=trees1.checkpath(core.base/h)
    if sig(p)!=signature:n['no_sig']+=1
    else:ok=allowed(p,want)
  n['kept_acts']+=len(ok);n['dropped_acts']+=len(want-ok)
  for root,d in batch:
   sanitize(root,d,ok);n['released']+=1
   m=json.loads((d/'done.json').read_text());n['removed']+=m['removed'];n['removed_fallback']+=m['removed_fallback'];n['asks']+=m['counts'].get('asked_provisions',0)
  if (j+1)%100==0:print(j+1,shard,round(time.time()-start),dict(n),flush=True)
 print('end',shard,round(time.time()-start),dict(n),flush=True)
if __name__=='__main__':
 clean(['run1','run2','run3','run4'],int(sys.argv[1]),int(sys.argv[2]),sys.argv[3:])
