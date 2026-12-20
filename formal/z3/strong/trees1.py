"""Tree reader. Raw UTF8 byte ranges -> provision-local Unicode code point offsets.
No changes to the build store. Only open shards passing external collection screening.
"""
from pathlib import Path
import json,hashlib,gzip,tarfile,itertools,os,re
from strong import rule,add,digest,require,ROLES

def checkpath(p):
 p=Path(p).resolve();require(not re.search('coe[-]ecthr|courts|p7-tax|austlii|/jud/',str(p),re.I),'restricted path')
 require(not any((x/'SEALED.md').exists() for x in [*p.parents,p]),'sealed');return p

def rows(d,table='node'):
 p=checkpath(d)/'tables'/(table+'.jsonl');compressed=not p.exists();p=checkpath(str(p)+'.gz' if compressed else p)
 with (gzip.open if compressed else open)(p,'rb') as f:
  for line in f:yield json.loads(line)

def blobs(d,want):
 p=checkpath(Path(d)/'blobs');want=set(want);require(all(re.fullmatch('[0-9a-f]{64}',h) for h in want),'hash format')
 def valid(buf,h):
  if hashlib.sha256(buf).hexdigest()==h:return buf
 out={}
 if (p/'blobs.tar.gz').is_file():
  with tarfile.open(checkpath(p/'blobs.tar.gz'),'r|gz') as f:
   for e in f:
    h=Path(e.name).name
    if h in want and e.isfile():out[h]=valid(f.extractfile(e).read(),h)
 else:
  for h in want:
   q=checkpath(p/h)
   if q.is_file():out[h]=valid(q.read_bytes(),h)
 return out

roles={'actor':'who','modality':'mode','cite':'reference','cross_reference':'reference','exception':'exception','list_item':'list','item':'list','amount':'quantity','numeric':'number'}
def provision(n,buf,children=(),**source):
 require(n['kind']=='provision' and n.get('quality','ok')=='ok' and n.get('state_printed','text')=='text','quality/state')
 require(len(n['segments'])==1,'multi-segment');h,a,b,*_=n['segments'][0];require(buf and 0<=a<b<=len(buf),'span or blob')
 # Caller supplies a digest-verified blob, not a re-encoding of index text.
 t=buf[a:b].decode('utf-8');r=rule(t,**{**source,'origin':'tree','provision_key':n.get('provision_key'),'expression_key':n.get('expression_key'),'tree_id':n.get('tree_id'),'blob':h,'start_byte':a,'end_byte':b,'label':n.get('label_raw'),'path':n.get('ext',{}).get('path')})
 for c in children:
  role=roles.get(c['kind'],c['kind']);segments=c.get('segments',[])
  if role not in ROLES or len(segments)!=1:continue
  h1,i,j,*_=segments[0]
  if h1!=h or not a<=i<j<=b:continue
  words=buf[i:j].decode();value=c.get('value',c.get('ext',{}).get('value',words));start=len(buf[a:i].decode())
  if role=='mode' and value not in ('must','may','must_not'):continue
  add(r,role,value,start,start+len(words),node=c.get('node_key'),via='tree')
 return r

def fallback(text,reason,faults,**source):
 require(reason and faults is not None,'missing tree log');r=rule(text,**{**source,'origin':'index','reason':reason})
 faults.write(json.dumps(r['source'],ensure_ascii=False,default=str)+'\n');return r

def shard(d,accept,onfault):
 """accept(instrument node) returns source dict or None. onfault(source,reason) required.
 One provision per row; identity keys are nullable, never mint missing values.
 """
 groups=[];want=set()
 for tid,it in itertools.groupby(rows(d),lambda n:n['tree_id']):
  tree=list(it);root=next((n for n in tree if n['kind']=='instrument'),None)
  if not root:continue
  source=accept(root)
  if not source:continue
  prov={n['node_key']:(n,[]) for n in tree if n['kind']=='provision'}
  if not prov:onfault(source,'no provisions');continue
  parents={n['node_key']:n.get('parent_key') for n in tree}
  for n in tree:
   if n['kind'] not in ROLES and n['kind'] not in roles:continue
   k=n.get('parent_key');seen=set()
   while k and k not in seen:
    seen.add(k)
    if k in prov:prov[k][1].append(n);break
    k=parents.get(k)
  for n,children in prov.values():
   for h,*_ in n.get('segments',[]):want.add(h)
   groups.append((source,n,children))
 data=blobs(d,want) if want else {}
 for s,n,ch in groups:
  src={**s,'shard':str(d),'tree_id':n['tree_id'],'provision_key':n.get('provision_key'),'expression_key':n.get('expression_key'),'ord':n.get('ord')}
  try:yield provision(n,data.get(n['segments'][0][0]),ch,**src)
  except (KeyError,IndexError,ValueError,TypeError) as e:onfault(src,str(e)[:120])
