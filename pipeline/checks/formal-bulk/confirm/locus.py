"""Incremental join, tuned panel. Uses scored events only: unlike G, J always means a question."""
from collections import defaultdict,Counter
import hashlib,gzip,json,time,os,sys
from pathlib import Path
sys.path.extend(['..','../broad/blind'])
import table,rate
rate.root=Path('../confirm');ids=rate.get('keys.json');A={i:s for i,s in rate.labels()[0].items() if 'X' not in s};keys=defaultdict(dict)
for i,(_,_,b,p,u,fp) in enumerate(ids,1):keys[b,p,u][fp]=i
kind=dict(P='fbrepeat',S='fbscalar',T='fbtick',G='fblexicon',J='fblocus')
family=dict(fbscalar='R',fbtick='T',fblexicon='D',fblocus='C');ver=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
def retrieve(b,p,u,K,I,d):
 seen=set();qs=defaultdict(set);cc,o,n,s=I[p,u];keys={k.encode() for k in K}
 with open('facts/'+b+'.tar','rb') as raw:
  raw.seek(o)
  class Bin:
   def read(self,z=-1):return raw.read(min(o+n-raw.tell(),z if z>=0 else n))
  with gzip.GzipFile(fileobj=Bin()) as f:
   for l in f:
    if l[2:34] not in keys:continue
    fp,t,*v=json.loads(l);k=K[fp]
    if t=='J':qs[k].add(kind[t]);continue
    seen.add(fp)
    for z,*_ in v[-1]:
     if z not in kind:continue
     # A unit with an oversized glossary needs a separate join for G.
     if z=='G' and d['formal']['abstain'].get('large_glossary'):continue
     qs[k].add(kind[z])
  assert seen==set(K)
 return {str(k):sorted(qs[k]) for k in K.values()}
def save(p,j):
 q=p.with_suffix('.new');q.write_text(json.dumps(j));q.replace(p)
p=Path('../confirm/locus-cache.json');cache=json.loads(p.read_bytes()) if p.exists() else {};Q={};calls=0
for b in table.parts():
 I=table.index(b);ds={(x['part'],x['unit']):x for x in table.rows(b)};changed=False
 for (B,a,u),K in keys.items():
  if b!=B:continue
  d=ds[a,u];sig=str([ver,b,a,u,I[a,u],d['version'],sorted(K.items())]);stamp=hashlib.sha256(sig.encode()).hexdigest()
  if stamp not in cache:cache[stamp]=retrieve(b,a,u,K,I,d);changed=True;calls+=1
  Q.update(cache[stamp])
 if changed:save(p,cache)
save(Path('../confirm/locus.json'),dict(question=Q,joined=len(Q),version=ver,classes=family));print(calls,len(Q),time.process_time())
