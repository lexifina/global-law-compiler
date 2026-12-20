"""Exact (unit, kind/year/number or article path, provision key) join on candidates only."""
import pyarrow as pa, pyarrow.compute as pc, pyarrow.parquet as pq
from numberset import *
import os,time
pa.set_cpu_count(1);pa.set_io_thread_count(1)
G=c.defaultdict(dict);C=c.Counter();NN=c.Counter();B=c.Counter()
for cc,u,k,d in map(json.loads,gzip.open('actgroups.gz')):
 if len(d)!=2:continue
 if cc=='tn' and d['ar'][0]+'/fr'!=d['fr'][0]:C['id_diff']+=1;continue
 if re.search('(?i)nomina|affectation|attribution de|mise [àa] la retraite|promotion|grade |titularisation|chargement|cessation de|expropriation|décoration|concession|changement de|mouvement|fixant la liste|nationalité|honneur',str(d)):C['individual']+=1;continue
 for l,(a,*_) in d.items():G[cc,u][a]=tuple(k),l
 C[cc]+=1
with gzip.open('extra.gz','wt',compresslevel=2) as dst:
 for (cc,u),M in G.items():
  while os.getloadavg()[0]>=88:time.sleep(10)
  path='../types-text/data/'+u+'/provisions.parquet';A=pa.array(M.keys());D=c.defaultdict(dict);cnt=0
  for raw in pq.ParquetFile(path).iter_batches(columns=['act_id','prov_id','text'],use_threads=False,batch_size=4096):
   b=raw.filter(pc.is_in(raw.column('act_id'),value_set=A));cnt+=len(b)
   for a,p,x in zip(*[b.column(j).to_pylist() for j in range(3)]):
    k,l=M[a];sub=p.split('#')[-1]
    if not x or len(x)>50000:continue
    D[k,sub][l]=(p,x)
  for d in D.values():
   if len(d)!=2:continue
   (la,(p,x)),(lb,(q,y))=sorted(d.items());NN[cc]+=1
   if x==y:B['dup',cc]+=1;continue
   if not re.search(r'\d',x) or not re.search(r'\d',y):B['nodigit',cc]+=1;continue
   B['paired',cc]+=1;print(json.dumps(('joined',cc,p+'|'+q,la,lb,x,y),ensure_ascii=False),file=dst)
  print(u,len(M),cnt,len(D))
print(C,NN,B)
