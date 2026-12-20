"""From proofs/, with /data/lint/venv/bin/python. No producer labels used as proof."""
import collections as C,json,hashlib,pathlib,re,math,sys
import pyarrow as pa, pyarrow.parquet as pq
pa.set_cpu_count(1); pa.set_io_thread_count(1)
P=pathlib.Path
h=lambda b:hashlib.sha256(b).hexdigest()
locks={f.name for f in P('improved/LOCKS').iterdir()}; tables={}
def read(file,case,cols):
 b=P(file+'.parquet').read_bytes(); tables[file]=h(b)
 t=pq.read_table(pa.BufferReader(b),columns=cols,filters=[('kind','=',case)],use_threads=False).to_pylist()
 d={a['id']:a for a in t}; assert len(t)==len(d); return d
q=read('quality','z3',['id','family','remaining','q','excellent'])
a=read('register/audit','Z3',['id','family','evidence']);assert a.keys()==q.keys()
rows=[]
for i,x in q.items():
 assert x['family']==a[i]['family']; e=json.loads(a[i]['evidence']); f=x['family']; country=e.get('record',{}).get('question',{}).get('doc',{}).get('cc') or e.get('cc') or '?'
 rows.append((f.split(':')[0],f,'+'.join(sorted(x['remaining'])) or 'none',country,i))
# Keep complete buckets whenever possible. Only pool residuals; use balanced splits.
groups=[]
for k in (4,3,2,1,0):
 buckets=C.defaultdict(list)
 for r in sorted(rows): buckets[r[:k]].append(r)
 rows=[]
 for key,b in buckets.items():
  if len(b)<50 and k: rows+=b; continue
  if len(b)<50:
   j=min(range(len(groups)),key=lambda j:len(groups[j]));groups[j]+=b;continue
  m=math.ceil(len(b)/400)
  for j in range(m): groups.append(b[j*len(b)//m:(j+1)*len(b)//m])
out=[];index={}
for g in groups:
 ids=[r[-1] for r in g]; n=len(g); assert 50<=n<=400
 a1,f,l,c=[r[0] if len(set(r))==1 else 'mixed' for r in list(zip(*g))[:4]]
 key=h(('\n'.join(ids)+'\n').encode()); name='z3-'+re.sub('[^a-zA-Z0-9-]','-',f if f!='mixed' else a1+'-mixed')+'-'+c.replace('?','unk')+'-'+key[:12]
 assert name not in index; index[name]=ids
 total=sum(q[i]['q'] for i in ids)
 out.append(dict(group=name,items=n,family=f,codes=l,cc=c,mean_q=total/n,priority=80*n-total,locked=sorted(locks & {name,name+'.lock',f,f+'.lock',a1,a1+'.lock',*ids})))
assert sorted(i for ids in index.values() for i in ids)==sorted(q)
out.sort(key=lambda g:(-g['priority'],g['group']))
print(json.dumps(dict(groups=out,ids=index,files=tables,locks_seen=sorted(locks),n=len(q),excellent=sum(r['excellent'] for r in q.values())),separators=(',',':')))
