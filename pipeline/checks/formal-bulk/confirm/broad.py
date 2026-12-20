"""Evaluate reader IDs against scored questions, not mere cues. Decode the sampled slice from signed archives.
Some Qs need joins: V2 instantiates the same sparse ID graph for the relevant acts; V3 reads exact C edge records.
Correlations across editions not assumed. Incremental cache per unit.
"""
from pathlib import Path
import os,json,sys,hashlib,collections,runpy,time
sys.path.append('..')
import table
from collections import defaultdict,Counter
get=lambda p:json.load(open(p));root=Path.cwd();blind=root.parent/'confirm';ids=get(blind/('keys.json' if (blind/'keys.json').exists() else 'ids.json'))
keys=defaultdict(dict)
for i,(l,_,b,p,u,fp) in enumerate(ids,1):keys[b,p,u][fp]=i
ver=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:14];cache=blind/'joined-cache.json';cached=get(cache) if cache.exists() else {};status=Counter();versions=Counter();answers=defaultdict(list)
write=lambda p,v:p.with_suffix('.tmp').write_text(json.dumps(v)) and p.with_suffix('.tmp').replace(p)

def calls(B,p,u,K,I,T):
 out=defaultdict(set)
 for r in table.facts(B,p,u,set(K),I):
  fp,k,l,a,i,seq,path,no,gone,N,F=r
  for kind,*z in F:
   if kind=='L':out[fp].add('fbseq')
   if kind=='T':out[fp].add('fbtime')
   if kind=='I':out[fp].add('fbband')
   if kind=='Q' and z[-2]!='quoted' and z[-1]:out[fp].add('fbterm')
   if kind=='G':out[fp].add('fbguard')
   if kind=='E':out[fp].add('fbexcept')
   if kind=='R':T.add(a)
   if kind=='P' and any(g[0]=='L' and g[2]==list(range(1,len(g[2])+1)) and 0<z[-1]<=len(g[2])+5 for g in F):out[fp].add('fbref')
 if T:
  from forest import Session
  class Mini:
   def q(self,name,c,*x):
    if c[0] in K:out[c[0]].add('fb'+name)
  s=Mini();s.refs=defaultdict(list);s.inv=defaultdict(dict);s.skip=Counter()
  for fp,k,l,a,i,seq,path,no,gone,N,F in table.facts(B,p,u,None,I):
   if a not in T or not no or len(path)!=1:continue
   bucket=s.inv[a,no[0]];bucket[no[1]]=None if no[1] in bucket else (fp,gone)
   for f in F:
    if f[0]=='R' and not gone and f[3]==no[0]:s.refs[a,no[0]].append((no[1],f[4],(fp,k,l,a,i,None),f[1],f[2]))
  Session.walk(s)
 return {k:sorted(v) for k,v in out.items()}

def edge(B,p,u,K,I,hs):
 seen={};dead=set();out=defaultdict(set)
 # header before any edges, stream scan; only decode C rows for sampled fps + deleted provision indices.
 import gzip
 cc,o,n,s=I[p,u];wanted={x.encode() for x in K}
 with open('facts/'+B+'.tar','rb') as raw:
  raw.seek(o)
  class Seg:
   def read(self,z=-1):return raw.read(min(o+n-raw.tell(),z if z>=0 else n))
  with gzip.GzipFile(fileobj=Seg()) as f:
   while block:=f.read(524288):
    if block[-1]!=10:block+=f.readline()
    for line in block.split(b'\n'):
     if line[2:34] in wanted and line[36:40]==b'"C",':
      fp,k,v,a,b,r,w,*_=json.loads(line);key=(fp,v,a,b)
      seen[key]=(r,w) if key not in seen else None
     elif b',true,' in line and line[36:40]!=b'"C",':
      x=json.loads(line)
      if len(x)==10 and x[8] is True:dead.add(x[7])
 for (fp,v,a,b),item in seen.items():
  if item and a and item[0] in ('resolved','self') and item[1] and item[1]!=v and item[1] not in dead:out[fp].add('fblink')
 for fp,z in hs:
  if fp in K and z in ('fbwalk','fbmissing'):out[fp].add(z)
 return {k:sorted(v) for k,v in out.items()}
for v2 in [True,False]:
 os.chdir(root.parent if v2 else root);bs=table.parts();n=0
 for b in bs:
  I=table.index(b);V={(x['part'],x['unit']):x['version'] for x in table.rows(b)};hits=None
  for (B,p,u),K in keys.items():
   if b!=B:continue
   sig=str([ver,v2,b,p,u,I[p,u],V[p,u],sorted(K)]);versions[V[p,u]]+=len(K)
   if sig not in cached:
    if v2:cached[sig]=calls(B,p,u,K,I,set())
    else:
     if hits is None:hits=[(h['fp'],h['g'].split('|')[0]) for h in table.hitrows(b)]
     cached[sig]=edge(b,p,u,K,I,hits)
    status['new']+=1
   for fp,qs in cached[sig].items():answers[K[fp]].extend(qs)
   n+=len(K)
  if status['new']:write(cache,cached)
 status['V2' if v2 else 'V3']=n
ready=[]
if status['V2']==len(ids):ready.extend('fbseq fbtime fbterm fbband fbguard fbexcept fbref'.split())
if status['V3']==len(ids):ready.extend('fblink fbwalk fbmissing'.split())
result=dict(counts=status,versions=versions,ready=ready,questions=answers,version=ver);write(blind/'joins.json',result);print(status,versions,Counter(q for qs in answers.values() for q in qs),time.process_time())
