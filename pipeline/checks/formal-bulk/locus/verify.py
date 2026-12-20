"""V6 second path: enumerate the cited act's whole header inventory and fresh citation rows.
For explicit glossary lookups recompute complete projected quoted head sets from the original index.
Independence: recomputes join/cardinality and inventory, NOT an alternative grammar/edition."""
from raw import *
import route6 as r,graph,time
qa=Path('qa');start=time.process_time();receipt=json.load(open(qa/'current.json'));req=defaultdict(lambda:defaultdict(list))
ver=hashlib.sha256(b''.join(Path(s).read_bytes() for s in ['verify.py','graph.py','route6.py','kit/engine.py','raw.py','table.py'])).hexdigest()
for line in gzip.open(qa/'current.gz'):
 if b'fblocus|' in line or b'fblexicon|' in line:
  h=json.loads(line);req[h['b']][h['part'],h['unit']].append(h)

def audit(d,records,hs):
 p=root/d['path'];safe(p);checks={};links=defaultdict(list);heads=Counter();gloss={};big=set();ref={};active=D['acts'](p,d)
 for h in hs:
  i=h['id'];fp=h['fp'];act,src=records[fp][3:5];checks[i]='unmatched'
  if h['err']:continue
  if h['g'].startswith('fblexicon|'):gloss[act]=set()
  else:
   dst,_,label,child,res=h['extra'];a,j=records[dst][3:5];links[(src,h['a'],h['end'],label,res)].append(i);ref[i]=(act,a,j,child[0] if child else None);heads[(a,label.lower())]=0
 sel=sorted(set(gloss)|{a for a,_ in heads});ids=pa.array(sel,type=pa.string());f=pq.ParquetFile(p/'provisions.parquet');idx=f.schema_arrow.get_field_index('act_id');groups=[]
 for j in range(f.num_row_groups):
  st=f.metadata.row_group(j).column(idx).statistics
  if st and st.has_min_max and bisect.bisect_left(sel,st.min)==bisect.bisect_right(sel,st.max):continue
  groups.append(j)
 if not sel:return checks
 cols=['act_id','path','text']
 if 'path' not in f.schema_arrow.names:cols.remove('path')
 for b in f.iter_batches(batch_size=4096,row_groups=groups,columns=cols,use_threads=False):
  for x in b.filter(pc.is_in(b.column('act_id'),value_set=ids)).to_pylist():
   t=x['text'];a=x['act_id'];path=x.get('path');assert active[a][2]=='ok'
   if not t:continue
   if len(t)>1500000:big.add(a);continue
   if path and len(path)==1 and isinstance(path[0],str) and (v:=r.headkey(path[0])) and (a,v) in heads:heads[(a,v)]+=1
   if a not in gloss:continue
   pack=r.E.pack(r.E.loadcode(active[a][1]))
   for m in r.q.finditer(t):
    w=r.E.FOLD(m[1]);tail=t[m.end():m.end()+90]
    if len(w)>=3 and w[0].isalpha() and w[-1].isalnum() and (r.intro.match(tail) or pack.markers['definition'].match(tail.lstrip())):gloss[a].add(int(hashlib.blake2b(w.encode(),digest_size=12).hexdigest(),16))
 seen=set()
 if links and graph.cstat(p,d)==graph.manifest.get(d['path']):
  q=p/'citations.parquet';source=pa.array(sorted({k[0] for k in links}),type=pa.string());cols='src_prov_id start end target_act_id target_prov_id target_path resolution'.split()
  for b in pq.ParquetFile(q).iter_batches(batch_size=32768,columns=cols,use_threads=False):
   rows=b.filter(pc.is_in(b.column('src_prov_id'),value_set=source))
   for src,x,y,a,j,path,res in zip(*(rows.column(z).to_pylist() for z in cols)):
    if not path:continue
    for i in links.get((src,x,y,path[0],res),()):
     act,A,J,c=ref[i];key=a or (act if res=='self' else None)
     if key==A and (not j or j==J) and (not c or len(path)>1 and path[1]==c):seen.add(i)
 for h in hs:
  i=h['id']
  if h['err']:continue
  if i in ref:
   a=ref[i][1];checks[i]='matched' if i in seen and heads[a,h['extra'][2].lower()]==1 and a not in big else 'unconfirmed_target'
  else:
   a=records[h['fp']][3];checks[i]='matched' if sorted(gloss[a])==h['op'][2:] and a not in big else 'inventory_drift'
 return checks
counts=Counter();results={};old=qa/'edge-cache.json';cache=json.load(old.open()) if old.exists() else {}
def save(path,data):
 tmp=path.with_suffix('.new');tmp.write_text(json.dumps(data));tmp.replace(path)
for b,by in req.items():
 idx=index(b);units={(d['part'],d['unit']):d for d in rows(b)}
 for (p,u),hs in by.items():
  d=units[p,u];code=hashlib.sha256(repr((ver,b,p,u,d['version'],d['sig'])).encode()).hexdigest();ds=cache.setdefault(code,{})
  if D['sig'](root/d['path'])!=d['sig']:ds={}
  else:
   todo=[h for h in hs if h['id'] not in ds]
   if todo:
    want={x for h in todo for x in [h['fp'],*more_fps(h)]};records={r[0]:r for r in facts(b,p,u,want,idx)};ds.update(audit(d,records,todo))
  for h in hs:
   k=h['id'];status=ds.get(k,'unmatched');counts[h['g'].split('|')[0]+str(h['hit'])+'|'+status]+=1;results[k]=status
 save(old,cache)
assert receipt['sha256']==json.load(open(qa/'current.json'))['sha256']
save(qa/'edge.json',dict(receipt=receipt['sha256'],version=ver,counts=counts,cpu=round(time.process_time()-start,3),checks=results));print(counts,round(time.process_time()-start,3))
