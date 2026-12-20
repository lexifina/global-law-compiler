"""Additional independent recomputation of occurrence counts for selected term packets.
Scans the indexed act, not an assertion of a full act in force. No terms written."""
from raw import *
from pathlib import Path
import time,re,hashlib,json
qa=Path('qa');start=time.process_time();receipt=json.load(open(qa/'current.json'));req=defaultdict(lambda:defaultdict(list));ver=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
for l in gzip.open(qa/'current.gz'):
 if b'fbusage|' in l:
  h=json.loads(l);req[h['b']][h['part'],h['unit']].append(h)

def audit(d,records,hs):
 out,_=rows_for(d,records);p=root/d['path'];safe(p);configs=defaultdict(list);obs=Counter();sizes=Counter();expected={};failed=set()
 for h in hs:
  fp=h['fp'];key=h['id'];a=records[fp][3]
  if fp not in out or h['err']:continue
  text=out[fp][0][h['a']:h['end']];word=' '.join(text.casefold().split());needle=re.escape(word)
  if records[fp][2] not in ('ja','ko','zh'):needle=r'(?<![^\W_])'+needle+r'(?![^\W_])'
  configs[a].append((key,re.compile('(?='+needle+')')));expected[key]=h['extra']
 if not configs:return {}
 ids=pa.array(sorted(configs));f=pq.ParquetFile(p/'provisions.parquet');idx=f.schema_arrow.get_field_index('act_id');sel=sorted(configs);groups=[]
 for j in range(f.num_row_groups):
  st=f.metadata.row_group(j).column(idx).statistics
  if st and st.has_min_max and bisect.bisect_left(sel,st.min)==bisect.bisect_right(sel,st.max):continue
  groups.append(j)
 for b in f.iter_batches(batch_size=4096,row_groups=groups,columns=['act_id','text'],use_threads=False):
  for x in b.filter(pc.is_in(b.column('act_id'),value_set=ids)).to_pylist():
   t=x['text'];a=x['act_id']
   if not t:continue
   if len(t)>1500000:failed.add(a);continue
   sizes[a]+=1;line=re.sub(r'\s+',' ',t.casefold().strip())
   for k,rx in configs[a]:
    if obs[k]<=expected[k][0]:obs[k]+=sum(1 for _ in rx.finditer(line))
 checks={}
 for a,group in configs.items():
  for k,_ in group:
   n,r,m=expected[k];checks[k]='matched' if min(n+1,obs[k])==r and sizes[a]==m and a not in failed else 'count_drift'
 return checks
counts=Counter();results={};old=qa/'inventory-cache.json';cache=json.load(old.open()) if old.exists() else {}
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
    want={h['fp'] for h in todo};records={r[0]:r for r in facts(b,p,u,want,idx)};ds.update(audit(d,records,todo))
  for h in hs:
   k=h['id'];status=ds.get(k,'unmatched');counts[str(h['hit'])+'|'+status]+=1;results[k]=status
 save(old,cache)
assert receipt['sha256']==json.load(open(qa/'current.json'))['sha256']
save(qa/'inventory.json',dict(receipt=receipt['sha256'],version=ver,counts=counts,cpu=round(time.process_time()-start,3),checks=results));print(counts,round(time.process_time()-start,3))
