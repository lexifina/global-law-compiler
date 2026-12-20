"""V7: check pointer against original columnar singleton, not resolver truth."""
from raw import *
import graph,time
qa=Path('qa');start=time.process_time();receipt=json.load(open(qa/'current.json'));req=defaultdict(lambda:defaultdict(list))
ver=hashlib.sha256(b''.join(Path(s).read_bytes() for s in ['verify.py','graph.py','route7.py','kit/engine.py','raw.py','table.py'])).hexdigest()
for line in gzip.open(qa/'current.gz'):
 if b'fbpin|' in line:
  h=json.loads(line);req[h['b']][h['part'],h['unit']].append(h)
def audit(d,records,hs):
 p=root/d['path'];safe(p);checks={};links=defaultdict(list)
 for h in hs:
  i=h['id'];fp=h['fp'];act,src=records[fp][3:5];checks[i]='unmatched'
  if not h['err']:links[src,h['a'],h['end'],h['op'][2],*h['extra']].append(i)
 if links and graph.cstat(p,d)==graph.manifest.get(d['path']):
  q=p/'citations.parquet';source=pa.array(sorted({k[0] for k in links}),type=pa.string());cols='src_prov_id start end target_path resolution grammar'.split()
  for b in pq.ParquetFile(q).iter_batches(batch_size=32768,columns=cols,use_threads=False):
   rows=b.filter(pc.is_in(b.column('src_prov_id'),value_set=source))
   for src,x,y,path,res,g in zip(*(rows.column(z).to_pylist() for z in cols)):
    if not path or len(path)!=1 or not path[0] or not path[0].isascii() or not path[0].isdecimal() or len(path[0])>7:continue
    for i in links.get((src,x,y,int(path[0]),res,g),()):checks[i]='matched'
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
