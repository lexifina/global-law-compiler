from recm import *
from broad2 import exclude
import gzip,collections as c,os,time,hashlib
wait=lambda:None
def wait():
 while os.getloadavg()[0]>=88:time.sleep(3)
A=[d for d in json.load(open('other.review')) if d['k']=='promised'];K=c.defaultdict(dict);J=[];stats=c.Counter()
for i,d in enumerate(A):
 u=d['unit'];p=d['part'];R=dict(i=i,part=p,unit=u,act=d['act'],prov=d['prov'],a=d['a'],b=d['b'],title=d['title'],year=None,ok=False,cites=0,orders=0,inline=[],made=[],prior=None);J.append(R);K[u,d['act']][d['prov'],d['a']]=R
for q in map(json.loads,gzip.open('promised_join.jsonl.gz')):
 if (q['unit'],q['act_id']) in K:
  for r in K[q['unit'],q['act_id']].values():
   if r['part']==q['part'] and r['prov']==q['prov_id']:r['prior']=q['incoming']
units={k[0] for k in K}
for i,x in enumerate(gzip.open('made_under.jsonl.gz')):
 if not i%5000:wait()
 q=json.loads(x);cc=q.get('target_unit');stats['w14']+=1
 if not cc or not q.get('target'):continue
 stats['linked']+=1
 if cc in units:stats['linked_in_units']+=1
 key=cc,q['target']['act_id']
 if key in K:
  for r in K[key].values():r['made'].append([q['id'],q['grade'],q['join']])
print(stats)
for p,u in sorted({(x['part'],x['unit']) for x in J}):
 wait(); path=('' if p=='national' else p+'/')+'index/'+u;ct=next((pl.Path('../'+q+'/data/'+path) for q in ('formal-bulk','wave14','types-text') if pl.Path('../'+q+'/data/'+path+'/citations.parquet').is_file() and pl.Path('../'+q+'/data/'+path+'/acts.parquet').is_file()),None)
 if not ct:print('none',path);continue
 ft=pq.ParquetFile(ct/'citations.parquet');U={x['act'] for x in J if x['unit']==u and x['part']==p};sources=c.defaultdict(set)
 for t in ft.iter_batches(columns=['src_prov_id','target_act_id'],use_threads=False):
  b=t.filter(pc.is_in(t[1],value_set=pa.array(sorted(U))))
  for a in b.to_pylist():
   g=a['src_prov_id'].partition('#')[0];h=a['target_act_id']
   if g!=h:sources[g].add(h)
 wait();T=pq.ParquetFile(ct/'acts.parquet');M=pa.array(sorted(U|set(sources)));L={}
 for t in T.iter_batches(columns=['act_id','title','kind','date_enacted','year'],use_threads=False):
  for q in t.filter(pc.is_in(t[0],value_set=M)).to_pylist():
   a=q['act_id'];s=q.get('title') or ''
   if a in L or not s or exclude(dict(cc=u.split('-')[0],act=a,title=s,evidence='',k='promised',unit=u,part=p,level='',url='')):L[a]=None;continue
   L[a]=q
 for a in U:
  if not L.get(a):continue
  for r in K[u,a].values():
   if r['part']!=p or L[a]['title'][:95]!=r['title'][:95]:continue
   r.update(year=L[a]['year'],date=L[a]['date_enacted'],ok=True,table=str(ct),volume=ft.metadata.num_rows)
 for g,S in sources.items():
  f=L.get(g)
  if not f:continue
  for h in S:
   for r in K[u,h].values():
    if not r['ok'] or r['part']!=p:continue
    r['cites']+=1
    if f['kind'] not in ('decree','regulation','order','resolution') and not re.search(r'(?i)decret|resoluci|reglam',g+' '+f['title'][:72]):continue
    r['orders']+=1
    if re.search(r'(?i)reglament|regulamen|ejecuci[oó]n|aplica[cç]|implemen',f['title'][:360]):r['inline'].append([g,f['year'],f['date_enacted'],f['title'][:240]])
json.dump(J,open('ob.json','w'),default=str,ensure_ascii=False);print('done',len(J),len(K),[(k,sum(bool(z[k]) for z in J)) for k in ['ok','cites','orders','inline','made']],sum(z['prior'] is not None for z in J))
