# held provisions only. New, in-memory text edits. Never load or submit packets.
import sys,json,gzip,hashlib,os,io,re,time,collections
from pathlib import Path as P
import formal
for k in ['TRACE','PROOFS','ARCH','ARCHIVE']:os.environ.pop(k,None)
b=P('proofs/register');w=sys.argv[1];wd=P('waves')/w;sys.path[:0]=[str(wd/'formal'),str(wd)];root=P('..').resolve()
sha=lambda x:hashlib.sha256(x).hexdigest()
if w=='w03':
 import core,run
 def sites(t,d):
  for v in core.local(dict(text=t,doc=d,second=None,second_text=None)):
   f={p for p in v.b if v.a.c in v.labels.get(p,{})};g=set(v.b)-f
   if v.a.kind=='item' and len(f)>=2 and g and v.a.p in f:
    yield v.a.i,v.a.j,sorted(g)[0],sorted(f-{v.a.p})[0],v.a.c
 def check(t,d,key,s):
  out={}
  for v in core.local(dict(text=t,doc=d,second=None,second_text=None)):
   if v.a.kind=='item':out[v.a.i]=bool(core.pick(run,v))
  return out.get(key),[j for j,a in out.items()if j!=key and a]
if w=='w04':
 import engines
 def sites(t,d):
  for p in engines.pairs(t,d['lang']):
   if p.same and not p.alt and p.b>=2 and 0<p.a<=p.b and engines.context(p):
    yield p.i,p.j,str(p.b+1),str(p.b if p.a!=p.b else p.b-1),None
 def check(t,d,key,s):
  out={p.i:u>15 for u,p in engines.run('formal',d,list(engines.pairs(t,d['lang'])),[io.StringIO(),io.StringIO()])}
  return out.get(key),[j for j,a in out.items()if j!=key and a]
if w=='w05':
 import base
 def sites(t,d):
  x=list(re.finditer('[0-9]+',t));y=re.findall('[0-9]+',ss)
  if x and all(len(m[0])<10 for m in x) and [int(m[0]) for m in x]==list(map(int,y)):
   m=x[-1];yield m.start(),m.end(),str(int(m[0])+1),'0'+m[0],None
 def check(t,d,key,s):
  row=base.run('formal',dict(text=t,doc=d,second_text=ss,second=d2))
  j=row and row['doc']['start']-d['start'];return bool(row and j==len(t[:key].encode())),[j]if row and j!=len(t[:key].encode())else []
if w=='w08':
 import check as ch
 def sites(t,d):
  v=ch.lex.get(ch.lang(d,t),'').split()
  for m in re.finditer(r'(?<= )\w+(?= \w+)',t):
   if m[0].lower() in v and not re.search(r'(?i)\b'+m[0]+r'\s+$',t[:m.start()]) and not re.match(r'(?i)\s+'+m[0]+r'\b',t[m.end():]):
    yield m.start(),m.end(),m[0]+' '+m[0],m[0]+' ',len(m[0])+1
 def check(t,d,key,s):
  out=[a for _,(a,j),k,*_ in ch.detect(d,t)];return key in out,[j for j in out if j!=key]
if w=='w09':
 import common,method
 def sites(t,d):
  x=common.parse(t,d)
  for e in x.edges:
   if e.external or e.child or e.ordinal or e.u==e.v:continue
   alt={n[2]for n in x.ns}-{e.u,e.v}
   if alt:yield e.a,e.b,str(e.u),str(min(alt)),None
 def check(t,d,key,s):
  x=common.parse(t,d);out=[e['a']for e in method.detect(x)]
  return (key in out if any(e.a==key for e in x.edges)else None),[j for j in out if j!=key]
# Only the referenced span. W08 locks only a word: expand to its paragraph within the same file.
import importlib.util
spec=importlib.util.spec_from_file_location('scope','waves/w08/shared.py');scope=importlib.util.module_from_spec(spec);spec.loader.exec_module(scope)
def read(d):
 if not d:return None
 f=(root/d['file']).resolve();assert f.is_relative_to(root/'corpora');r=f.read_bytes();assert sha(r)==d['sha'];i,j=d['start'],d['end']
 if w=='w08':
  d['start']=r.rfind(b'\n',0,i)+1;h=r.find(b'\n',j);d['end']=h if h!=-1 else len(r)
 s=r[d['start']:d['end']].decode()
 if scope.skip(d) or scope.ban.search(d['file']+' '+s)or len(s)>12000:return ''
 return s
def edit(raw,d,u):
 x,y=d['start'],d['end'];a=raw[:x]+u.encode()+raw[y:];return dict(d,sha=sha(a),end=x+len(u.encode()))
seen=set();num=0;out=collections.Counter();start=time.monotonic();t0=time.process_time()
with open(b/(w+'.jsonl'),'w') as f:
 for (ps,r),e in zip(map(json.loads,gzip.open(b/'records.gz')),map(json.loads,gzip.open(b/'evidence.gz'))):
  if ps[0].split('/')[1]!=w or not e['permitted_source_hash']:continue
  q=r['question'];d,d2=q['doc'],q['second'];t=read(d);ss=read(d2)
  if not t or (w=='w05' and not ss)or (w=='w03'and ss) or sha(t.encode())in seen:continue
  seen.add(sha(t.encode()))
  for i,j,flip,keep,s in sites(t,d):
   a,y=check(t,d,i+(s if w=='w08' else 0),s)
   if a!=False:continue
   raw=(root/d['file']).read_bytes();assert sha(raw)==d['sha'];num+=1
   for repl,want in [(flip,True),(keep,False)]:
    u=t[:i]+repl+t[j:];assert u!=t;new=edit(raw,d,u);g=i+(s if w=='w08' else 0);ans,x=check(u,new,g,s)
    # W08 has no flag at the synthetic new location on base; preserve all real alarms.
    moved=[z+(len(u)-len(t)if z>=j else 0)for z in y];surprise=sorted(x)!=sorted(moved)
    stat='lost_site'if ans is None else 'wrong' if ans!=want else 'match';out[stat,want,surprise]+=1
    print(json.dumps(dict(wave=w,id=e['receipt'],doc=d['sha'],start=d['start'],end=d['end'],i=i,j=j,change=repl if w!='w08' else 'repeat'if want else 'double space',new=new['sha'],base=a,want=want,observed=ans,status=stat,collateral=surprise)),file=f,flush=True)
   break
  if num==20:break
 print(w,num,len(seen),out,round(time.monotonic()-start,3),round(time.process_time()-t0,3))
