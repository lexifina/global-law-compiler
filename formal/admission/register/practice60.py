# Public practice-A only; isolated; not competition results or law. No linkage, scoring, submission, sealed data or retrieval.
import sys,json,os,re,importlib.util,hashlib,time,tempfile,collections
from pathlib import Path as P
import formal
from cases import packets
from calendar import monthrange
for k in ['TRACE','PROOFS','ARCH','ARCHIVE','W12_RUN']:os.environ.pop(k,None)
w=int(sys.argv[1]);assert w in [2,6,10,11,12];name='w%02d'%w;b=P('proofs/register');wd=P('waves')/name;sys.path[:0]=[str(wd/'formal'),str(wd)]
spec=importlib.util.spec_from_file_location('scope','waves/w08/shared.py');scope=importlib.util.module_from_spec(spec);spec.loader.exec_module(scope)
sha=lambda x:hashlib.sha256(x).hexdigest()
fp=P('kit/cases/data/v11')/name/'practice-A.parquet';assert any(line.split()==[sha(fp.read_bytes()),str(fp.relative_to('kit/cases'))] for line in open('kit/cases/SHA256SUMS') if str(fp.relative_to('kit/cases'))in line)
# Site, source value and references, observation on a full packet, and local literal predicate independent of solver.
if w==2:
 import check as m
 def sites(p):
  for r in m.records(p['second_text']):
   if r.neg and r.end and str(r.end)<'2026-12-16' and any(m.typed(r,p['text'],v)for v in re.finditer(m.form(r),p['text'])):
    s=p['second_text'];token='Ended: '+str(r.end)
    if s.count(token)!=1:continue
    i=s.index(token)+7;yield i,i+10,['2026-12-16','2026-12-17','2026-12-15','2026-12-14'],r.code
 def expected(x,key):return x<'2026-12-16'
 def observe(p,i,key):
  rs=list(m.records(p['second_text']));ids={r.code for _,a,b,r in m.detect(p,p['text'],rs)};return (key in ids if any(r.code==key and r.end for r in rs) else None),ids-{key}
elif w==6:
 import detect as m
 def sites(p):
  u=p['second_text'];n,k=m.heading(u);labels=sorted({v for v,_ in m.marks(u[k:])})
  if n and labels and max(labels)<490 and 'contrair' not in u:
   for i,j in m.arcs(p['text'],n):
    if int(p['text'][i:j]) in labels:yield i,j,[str(x)for x in [max(labels)+1,max(labels)+2]]+['0'+p['text'][i:j]]+[str(x)for x in labels[:2]],labels
 def expected(x,key):return int(x) not in key
 def observe(p,i,key):
  v=m.detect(p,lambda *a:None);ids={v[0]} if v else set();n,k=m.heading(p['second_text']);return (i in ids if any(a==i for a,z in m.arcs(p['text'],n)) else None),ids-{i}
elif w==10:
 import cli as m
 def sites(p):
  c=p['doc']['cc']
  if c not in m.pat:return
  bs=list(m.parse(p['second_text'],c,True))
  for a in m.parse(p['text'],c):
   vals={z.v for z in bs if z.k==a.k}
   if a.v not in vals:continue
   edits=[str(x)for x in range(13,29) if x not in vals][:2]+['0'+p['text'][a.l:a.h]]
   yield a.l,a.h,edits,vals
 def expected(x,key):return int(x) not in key
 def observe(p,i,key):
  c=p['doc']['cc'];y=m.emit('formal',p,m.choose);ids={len(p['text'].encode()[:y['doc']['start']].decode())} if y else set()
  return (i in ids if any(a.l==i for a in m.parse(p['text'],c)) else None),ids-{i}
elif w==11:
 import run as m
 def sites(p):
  t=m.target(p)
  if not t:return
  for a in t.opts:
   d=a.date;yield d.pos,d.stop,days(t.ad.day),t.ad.day
 def expected(x,key):return int(x)!=key
 def observe(p,i,key):
  t=m.target(p);y=m.find(p,t);ids={len(p['text'].encode()[:y['doc']['start']].decode())} if y else set()
  return (i in ids if t and any(a.date.pos==i for a in t.opts) else None),ids-{i}
else:
 import check as m
 def sites(p):
  c=m.context(p)
  if not c:return
  t,k,s,ds=c
  for d in ds:
   if m.eligible(t,k,d):yield d.a,d.b,days(s.d),s.d
 def expected(x,key):return int(x)!=key
 def observe(p,i,key):
  c=m.context(p)
  if not c:return None,set()
  y=m.check(p,*c);ids={y[0].a} if y else set()
  return (i in ids if any(d.a==i for d in c[-1]) else None),ids-{i}
def days(x):return [str(x)]+[str(z)for z in range(15,19) if z!=x][:3]+[str(x).zfill(2)]
start=time.monotonic();count=collections.Counter();result=[];sites_seen=0
with tempfile.TemporaryDirectory(dir=b) as tmp:
 if w==2:os.environ['ARCHIVE']=tmp+'/two'
 if w==12:os.environ['W12_RUN']=tmp
 which='second_text'if w==2 else 'text';side='second' if w==2 else 'doc'
 for serial,p in enumerate(packets(w,'practice','A',version='1.1')):
  if not p['second_text'] or scope.skip(p['doc'])or scope.skip(p['second'])or scope.ban.search(p['text']+' '+p['second_text']):continue
  for k,v in [('text','doc'),('second_text','second')]:assert sha(p[k].encode())==p[v]['sha']
  t=p[which]
  for i,j,edits,key in sites(p):
   x=t[i:j];e=expected(x,key);a,h=observe(p,i,key)
   if a!=e or h:continue
   sites_seen+=1
   for z in dict.fromkeys(edits):
    if x==z:continue
    u=t[:i]+z+t[j:];y=expected(z,key);q={**p,which:u,side:dict(p[side],end=len(u.encode()),sha=sha(u.encode()))}
    o,other=observe(q,i,key);status='lost' if o is None else 'opposed' if o!=y else 'match';change='flip' if y!=e else 'stable';count[status,change,bool(other)]+=1
    result.append(dict(row=serial,at=i,end=j,edit=z,base=a,expected=y,observed=o,status=status,other_count=len(other)))
   break
(b/(name+'p60.json')).write_text(json.dumps(result))
print(name,sites_seen,len(result),count,round(time.monotonic()-start,3))
