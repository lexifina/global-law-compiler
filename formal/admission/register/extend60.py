# / plain discovery receipts only. No challenge or scoring inputs.
import sys,json,gzip,hashlib,os,re,time,collections,importlib.util,calendar
from pathlib import Path as P
import formal
for k in ['TRACE','PROOFS','ARCH','ARCHIVE']:os.environ.pop(k,None)
b=P('proofs/register').resolve(); w=sys.argv[1];wd=(P('waves')/w).resolve();sys.path[:0]=[str(wd/'formal'),str(wd),str(P('../engine').resolve())];root=P('..').resolve()
sha=lambda x:hashlib.sha256(x).hexdigest()
spec=importlib.util.spec_from_file_location('scope','waves/w08/shared.py');scope=importlib.util.module_from_spec(spec);spec.loader.exec_module(scope)
if w=='w01':
 os.chdir(wd);import detect as c
 def candidates(t,d):
  return c.propose(t,d['lang'])
 def sites(t,vs):
  for v in vs:
   if v.k!='day' or v.y>30 or v.x>v.y or v.x<=0 or not re.fullmatch('[0-9]{1,2}',t[v.a:v.b])or v.x!=int(t[v.a:v.b]):continue
   if v.y!=calendar.monthrange(*v.parts[:2])[1] or v.x!=v.parts[2]:continue
   yield v.a,v.b,'31',str(25 if v.x!=25 else 26), v.parts[:2]
 def check(t,d,vs,i,expected):
  ids={v.a for score,v,x in c.detect(t,d,vs)}
  return (i in ids if any(v.a==i and v.k=='day' and v.parts[:2]==expected for v in vs) else None),sorted(ids-{i})
elif w=='w07':
 import run as c
 def candidates(t,d):return c.parse(t)
 def sites(t,vs):
  for g in c.flat(vs):
   for a,z,y in zip(g,g[1:],g[2:]):
    if not (z.token.isascii() and z.token.isdigit() and a.n+1==z.n==y.n-1 and z.n<100 and len(z.token)==len(str(z.n))):continue
    yield z.a,z.b,a.token,'0'+z.token,z.style
 def check(t,d,vs,i,expected):
  v=c.detect(vs,t,d);ids={v[2].a} if v else set()
  return (i in ids if any(v.a==i and v.style==expected for v in vs) else None), sorted(ids-{i})
else:raise ValueError(w)
seen=set();num=0;out=collections.Counter();start=time.monotonic();t0=time.process_time()
with open(b/(w+'e60.jsonl'),'w') as f:
 for (ps,r),e in zip(map(json.loads,gzip.open(b/'records.gz')),map(json.loads,gzip.open(b/'evidence.gz'))):
  if not e['permitted_source_hash']:continue
  d=r['question']['doc'];path=(root/d['file']).resolve();assert path.is_relative_to(root/'corpora')
  a,h=d['start'],d['end'];key=d['sha'],a,h
  if key in seen or scope.skip(d) or h-a>12000:continue
  raw=path.read_bytes();assert sha(raw)==key[0];t=raw[a:h].decode()
  if scope.ban.search(d['file']+' '+t):continue
  seen.add(key);vs=candidates(t,d)
  for i,j,flip,keep,s in sites(t,vs):
   ans,other=check(t,d,vs,i,s)
   if ans!=False or other:continue
   for v,want in [(flip,True),(keep,False)]:
    u=t[:i]+v+t[j:];assert t!=u;data=raw[:a]+u.encode()+raw[h:];nd=dict(d,sha=sha(data),end=a+len(u.encode()))
    y,x=check(u,nd,candidates(u,nd),i,s)
    status='lost' if y is None else 'opposed' if y!=want else 'match';out[status,want,bool(x)]+=1
    print(json.dumps(dict(id=e['receipt'],doc=key[0],start=a,end=h,i=i,j=j,edit=v,new=nd['sha'],expected=want,observed=y,other=x)),file=f,flush=True)
   num+=1;break
  if num>=20:break
print(w,num,len(seen),out,round(time.monotonic()-start,3),round(time.process_time()-t0,3))
