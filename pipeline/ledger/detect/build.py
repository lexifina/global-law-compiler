from common import *
import credit,subsequent
from imports import alias,bulk,extra
import duckdb,pyarrow as pa,pyarrow.parquet as pq
M={'world comparison':'comparison','ast':'tree','z3':'Z3','global':'comparison','world':'comparison','lean':'Lean'}
# These are the dated page checks, not an inference from URL availability.
verified='T7 T8 T9 T10 G3 G6 G7 L3 L5 Z2 Z7'.split()
expl={'T7':2,'T8':3,'T9':3,'T10':7,'G3':1,'G5':5,'G6':8,'G7':3,'R1':3,'L3':1,'L5':1,'L1':4,'Z2':4,'Z7':4}
def blind5():
 # Blind readers were not the finders. The discovery method is masked in the questionnaire.
 source=W/'w05/blind.jsonl';v={x['id']:x for x in lines('inputs/w05-blind.jsonl')}
 a={x['id']:x for x in lines(source)};existing={x['id'] for x in lines(W/'w05/evidence.jsonl')}
 assert len(a)==26 and a.keys()==v.keys() and len(existing)==11 and existing<=v.keys()
 for i,x in a.items():
  if i in existing:continue
  vote=v[i];r=vote['verdict'];assert not vote['seen'] and r in ('error','lead') and x['wave']==vote['wave']==5
  yield dict(src='blind05:'+i,part='research',unit=x['country'],cc=x['country'],act=x['act'],prov=x['provision'].strip(),words=x['quote'],lang=x['lang'],url=x['url'],level=None,why=vote['why']+' / '+vote['counter'],title=None,target=None,file=None,detector=None,version=None,asof=None,commit=None,kind=wave[5],status='once' if r=='error' else 'lead',first=None,found=[],checked=['blind05:'+i+':'+r],tax=bool(tax.search(x['act'])),wave=5,origin=i,rawtype='blind question',verification=r)

def examples():
 evidence={x['id']:x for x in lines('inputs/official.jsonl')}
 put('ledger/official.json',evidence)
 for f in ['inputs/examples']+sorted(glob.glob('inputs/wlform-*')):
  docs={x['id']:x for x in lines(f)}
  if f=='inputs/examples':
   for y in lines(W/'w05/evidence.jsonl'):docs.setdefault(y['id'],y)
  for i,x in docs.items():
   w=x.get('wave',0);k=wave[w or (expl.get(i,0) if x['result']=='error' else 0)]
   if i=='11-01':k=wave[3]
   a=x.get('act','');r=x['result'];m=x['method']; p=x.get('pipeline',[])
   online=r=='error' and ((w and (w in [1,7,8] or i in ['w03-129','11-01'])) or (not w and i in verified))
   check=evidence.get(i)
   if check:
    assert check['wave']==w
    if check['official']=='same text':
     if check['url']:x['url']=check['url']
     online=r=='error' and w not in (6,9,10,11,12)
   status='official' if online else 'lead' if r=='lead' or (w in [6,9,10,11,12] and r=='error') else 'once' if r=='error' else 'rejected'
   if m=='control':status='control'
   if i=='11-02':status='decided'
   first=alias(m,w,p); found=[first] if m!='control' else []
   if f=='inputs/wlform-adjudicated':   # errors-fix 17 Dec: formal errors decided by lead adjudication carry their own kind and formal-yield's credit
    from families import family as _fam
    if x.get('kind') in _fam:k=x['kind']
    found=sorted(set(found)|(set(x.get('also_found') or [])&set(methods)))
   if w in [7,1] and online: found=sorted({alias(z,w,p) for z in p}|set(found))
   # Cross-check with scoreboard counts. In these waves the initial method list
   # names the shortlists; trailing arithmetic and page checks are not finds.
   if r=='error' and w in (2,5) or i=='D002':
    found=sorted(set(found)|{alias(v,w) for v in p if v in ('script','tree','formal','world','world comparison','reading','Z3')})
   if i=='w03-129':found=sorted(set(found)|{'script'})
   if i=='11-02':found=['records'];first='records'
   checked=[str(z) for z in p if z not in found and M.get(z,z) not in found and not(z=='formal' and 'Z3' in found) and not(w in [1,7] and online)]
   if check:checked.append('official: '+check['official']+' '+str(check['checked_on']))
   nominated=[] if i in credit.unflagged else list(found)
   if i=='w03-129':
    nominated.append('Z3');checked.append('Z3 nomination, no correct repair')
   first,found,checked=credit.credit(i,w,first,found,checked)
   yield dict(nominated=nominated,src=f+':'+i,part='research',unit=x['country'],cc=x['country'],act=a,prov=x.get('provision',''),words=x.get('quote',''),lang=x.get('lang'),url=x.get('url'),level=None,why=x.get('why'),title=x.get('title'),target=None,file=None,detector=None,version=None,asof=None,commit=None,kind=k,status=status,first=first,found=sorted(found),checked=checked+([x['checked']] if x.get('checked') else []),tax=bool(tax.search(a)),wave=w,origin=i,rawtype=x.get('type'),verification=r)

# Pin scan order: equally ranked copies inherit the first source row.
ERRORS=R/'db/errors_for_ledger.duckdb'   # errors-fix 17 Dec: a hard link to the last finished errors DB, moved forward by build_errors_db.py only while no refresh runs (was errors.duckdb, replaced mid-import)
def dbrows():
 global built_at
 db=duckdb.connect(str(ERRORS),read_only=True,config={'threads':1,'memory_limit':'1500MB'})
 built_at=str(db.execute('select built_at from meta').fetchone()[0])
 cur=db.execute('''with v as (select id,max(verdict) filter(reader='A') a,max(verdict) filter(reader='B') b from verdicts group by id)
 select f.*,v.a,v.b from v_faults f left join v using(id)''')
 cols=[z[0] for z in cur.description]; groups=C.defaultdict(list)
 mirrors=[]
 for r in cur.fetchall():
  x=dict(zip(cols,r))
  # Feed exports our own adjudications back to the DB. Never reimport as independent discoveries.
  if x['detector']=='reading' and x['explanation'].startswith('Both readers judged this '):
   mirrors.append(x);continue
  groups[x['part'],x['unit']].append(x)
 if mirrors:
  tab=pa.Table.from_pylist(mirrors);pq.write_table(tab,'ledger/mirrors.tmp',compression='zstd');os.replace('ledger/mirrors.tmp','ledger/mirrors.parquet')
 put('ledger/mirrors.json',dict(db=built_at,rows=len(mirrors),with_votes=sum(bool(x['a'] or x['b']) for x in mirrors)))
 db.close()
 cache=json.load(open('ledger/acts.json')) if os.path.exists('ledger/acts.json') else {}
 for (part,u),xs in groups.items():
  path=folder(part,u)/'acts.parquet'; ck=part+':'+u; attrs={}
  if part!='jud' and path.exists() and not (path.parent/'SEALED.md').exists():
   sig=path.stat().st_mtime_ns; ids={x['act_id'] for x in xs}
   if ck in cache and cache[ck][0]==sig:attrs=cache[ck][1]
   if ids-attrs.keys():
    for b in pq.ParquetFile(path).iter_batches(columns=['act_id','language','title','official_url'],use_threads=False):
     for id_,l,t,url in zip(*(c.to_pylist() for c in b.columns)):
      if id_ in ids:attrs[id_]=[l,t,url]
    for i in ids:attrs.setdefault(i,[None]*3)
    cache[ck]=[sig,attrs]
  for x in xs:
   assert x['basis'] in ('mechanical','reading');a=x['act_id']; lang,title,link=attrs.get(a,[None]*3); m='script' if x['basis']=='mechanical' else 'reading'
   st='withdrawn' if x['state']=='withdrawn' else 'copy' if x['confirmed'] and x['a']==x['b']=='right' else 'attested' if x['confirmed'] else 'rejected' if x['a']==x['b']=='wrong' else 'unsettled' if x['read_a'] and x['read_b'] else 'once' if x['read_a'] or x['read_b'] else 'flag'
   yield dict(src='db:'+ck+':'+x['id'],origin=x['id'],part=part,unit=u,cc=(x['cc'] or u).split('-')[0],act=a,prov=x['prov_id'],words=x['words'],lang=lang,url=x['official_url'] or link,level=x['level'],why=x['explanation'],title=title,kind=kind.get(x['kind'],x['kind'] if part=='jud' else 'Other, to classify later'),status=st,first=m,found=[m],checked=[z+':'+x[z] for z in 'ab' if x[z]],tax=bool(tax.search(' '.join([a or '',title or '',x['file'] or '']))),wave=None,rawtype=x['kind'],verification=x['state'],target=x['target_citation'],file=x['file'],detector=x['detector'],version=x['detector_version'],asof=x['as_of'],commit=x['corpus_commit'])
 put('ledger/acts.json',cache)
rank='control decided withdrawn lead flag once unsettled rejected attested copy official'.split()
def group(x):
 # Conservative fingerprint. Keep distinct short quotations and unrelated boilerplate apart.
 s=' '.join((x['words'] or '').split());a=x['act'];p=x['prov'];t=x['title']
 if x.get('coordinate'):return uid(tuple(json.loads(x['coordinate'])))
 # Same revocation note, same URL and art. 31; identical text including the following decree number and date.
 if x['src'] in {'bulk08:s8a-030','bulk08:s8b-b307'}:return uid('br:decreto/2024/63728#art:31 pelo pelo')
 key=(x['kind'],x['cc'],x.get('target'),s)
 if x['kind']=='Other, to classify later':key+=(x.get('rawtype'),)
 if x['part']=='research':return uid(key+(a,p,x['origin'] if x['src'].startswith('reads') else None))
 if len(s)<80 or not t:return uid(key+(a,p,x['why']))
 return uid(key+(' '.join(t.casefold().split()),x['why']))

def publish(rows):
 out='ledger/'; groups=C.defaultdict(list);raw=[]
 for x in rows:
  for k in ('words','title','why','url','prov','act','lang','cc','rawtype','verification'):
   if x.get(k)!=None and not isinstance(x[k],str):x[k]=str(x[k])
  x['coordinate']=json.dumps(x['place']) if x.get('place') else None
  x.pop('place',None)
  x.setdefault('nominated',x['found'])
  assert set(x['found'])<=set(methods),x['found'];x['key']=group(x);groups[x['key']].append(x);raw.append(x)
 clean=[]
 for g in groups.values():
  x=dict(max(g,key=lambda y:rank.index(y['status'])))
  x['tax']=any(y['tax'] for y in g); x['links']=sorted({y['src'] for y in g});x['copies']=len(g)
  x['nominated']=sorted({m for y in g for m in y['nominated']})
  x['found_by']=sorted(set(itertools.chain(*(y['found'] for y in g)))); x['also']=sorted(set(x['found_by'])-{x['first']}) if x['first'] else [];x['checked']=sorted(set(itertools.chain(*(y['checked'] for y in g))))
  if {'copy','rejected'}<={y['status'] for y in g}:x['status']='unsettled'
  if any(y['status']=='withdrawn' for y in g):x['status']='withdrawn'
  x['scope']='control' if x['status'] in ('decided','control') else 'court' if x['part']=='jud' or x['level']=='courts' else 'tax' if x['tax'] else 'law'
  clean.append(x)
 for n,r in [('sources',raw),('findings',clean)]:
  f=out+n+'.parquet';pq.write_table(pa.Table.from_pylist(r),f+'.tmp',compression='zstd');os.replace(f+'.tmp',f)
 stats=dict(asof=now(),db=built_at,raw=len(raw),distinct=len(clean),source=C.Counter(x['part'] for x in raw),scope=C.Counter(x['scope'] for x in clean),status=C.Counter(x['status'] for x in clean if x['scope']=='law'))
 print(stats);put('ledger/audit.json',stats)
if __name__=='__main__':publish(itertools.chain(dbrows(),examples(),bulk(),extra(),subsequent.rows13(),subsequent.rows14(),blind5()))
