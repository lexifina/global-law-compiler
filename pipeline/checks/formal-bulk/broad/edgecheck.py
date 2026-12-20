"""Verify actual evidence of links, not just path arithmetic. Use Parquet scan by source ID;
for each witness, recompute provision hashes, slices, endpoints and resolution from held indexes.
No use of transient adjacency lists or stored 'C' fact rows. This tests index fidelity not legal truth.
"""
from raw import *
import time
from audit import save
import graph
cache=Path('qa/edges');cache.mkdir(exist_ok=True)
version=hashlib.sha256(Path('edgecheck.py').read_bytes()).hexdigest()
def probe(d,hs,rs):
 p=root/d['path'];safe(p);q=p/'citations.parquet'
 bad=lambda err:{h['id']:err for h in hs}
 if not q.is_file() or graph.cstat(p,d) in ([-1],[]) or D['sig'](p)!=d['sig']:return bad('drift')
 want=defaultdict(set);look=defaultdict(set);sources=set();verdict={}
 for h in hs:
  f=h['fp'];a,b=h['a'],h['end'];w=h['extra'];g=h['g'].split('|')[0];v=h['id']
  if g=='fblink':
   assert rs[f][7]==w[2] and rs[w[0]][7]==w[1]
   pairs=[(f,a,b,w[0])]
  elif g=='fbmissing':
   assert len(w)==2 and all(rs[z][3]==rs[f][3] for z in w)
   pairs=[(f,a,b,None)]
  else:
   assert g=='fbwalk';_,vs,links,end=w
   path=[k[0] for k in links]+(end or [f]);assert vs==[rs[z][7] for z in path] and path[0]==f
   pairs=[(*l,z) for l,z in zip(links,path[1:])]
  for y,i,j,z in pairs:
   src=rs[y][4];sources.add(y);key=(src,i,j);want[v].add(key)
   goal=(rs[z][3],rs[z][4],None) if z else (rs[y][3],None,str(h['op'][1]))
   look[key].add((y,goal,v))
 out,c=rows_for(d,{f:rs[f] for f in sources});matches=defaultdict(set);conflict=set();found=defaultdict(set)
 ids=pa.array(list(set(x[0] for x in look)),type=pa.string());parts=['src_prov_id','start','end','raw','target_act_id','target_prov_id','target_path','resolution']
 for block in pq.ParquetFile(q).iter_batches(32768,columns=parts,use_threads=False):
  selected=block.filter(pc.is_in(block.column('src_prov_id'),value_set=ids))
  for src,a,b,t,act,i,path,state in zip(*(selected.column(k).to_pylist() for k in parts)):
   key=(src,a,b)
   if key not in look:continue
   for y,(ta,ti,x),v in look[key]:
    if y not in out:continue
    if out[y][0][a:b]!=t:continue
    if act==ta and ((x is None and i==ti and state in ('self','resolved')) or (x and not i and state=='not_found_in_act' and len(path or [])==1 and str(path[0])==x)):
     matches[v].add(key)
    else:conflict.add(v)
 for v,keys in want.items():verdict[v]='conflict' if v in conflict else 'matched' if keys==matches[v] else 'missing'
 return verdict

def main():
 rev=json.load(open('qa/current.json'));groups=defaultdict(list);z={};cpu=0;tot=Counter()
 with gzip.open('qa/current.gz') as fp:
  for line in fp:
   h=json.loads(line)
   if h['g'].split('|')[0] in ('fblink','fbmissing','fbwalk'):groups[h['b']].append(h)
 for b,hs in sorted(groups.items()):
  start=time.process_time();idx=index(b);ds={(x['part'],x['unit']):x for x in rows(b)};p=cache/(b+'.json');prev={}
  if p.exists():prev=json.load(p.open())
  if prev.get('version')!=version:prev=dict(cpu=0,version=version,checks={})
  data=prev['checks'];todo=defaultdict(list)
  for h in hs:
   if h['id'] not in data:todo[h['part'],h['unit']].append(h)
  for (k,u),batch in todo.items():
   wanted={f for h in batch for f in [h['fp'],*more_fps(h)]};rs={r[0]:r for r in facts(b,k,u,wanted,idx)}
   data.update(probe(ds[k,u],batch,rs))
  if todo:
   prev['cpu']+=time.process_time()-start;save(p,prev);print(b,len(todo),round(prev['cpu'],3),Counter(data.values()),flush=True)
  cpu+=prev['cpu']
  for h in hs:z[h['id']]=data[h['id']];tot[h['g'].split('|')[0]+'|'+str(h['hit'])+'|'+data[h['id']]]+=1
 print(tot);save(Path('qa/edge.json'),dict(version=version,receipt=rev['sha256'],checks=z,counts=tot,cpu=cpu))
if __name__=='__main__':main()
