"""Indexed access to immutable archives, without unpacking or materialising source text."""
from pathlib import Path
import json,gzip,re,heapq,os,hashlib,io
from collections import Counter,defaultdict
import pyarrow.parquet as pq

def parts():return sorted(f.stem for f in Path('index').glob('b[0-9][0-9][0-9].json'))
def rows(b):return json.load(open('roll/'+b+'.json'))['rows']
def index(b):return {(p,u):(c,o,n,s) for p,u,c,o,n,s in json.load(open('index/'+b+'.json'))['units']}

def facts(b,p,u,want=None,idx=None):
 """Iterate compact records. want=finite FP set for retrieval; only decode requested records."""
 cc,o,n,s=(idx or index(b))[p,u];left=set(want) if want is not None else None
 with open('facts/'+b+'.tar','rb') as raw:
  raw.seek(o)
  # tar member isolation for gzip's multi-member look-ahead.
  class Segment:
   def read(self,z=-1):return raw.read(min(o+n-raw.tell(),z if z>=0 else n))
  with gzip.GzipFile(fileobj=Segment()) as f:
   if left is None:
    for line in f:yield json.loads(line)
   else:
    keys={k.encode() for k in left}
    while keys:
     block=f.read(524288)
     if not block:break
     if block[-1]!=10:block+=f.readline()
     for line in block.split(b'\n'):
      if line[2:34] in keys:
       r=json.loads(line);assert r[0].encode()==line[2:34];yield r;keys.remove(line[2:34])
    assert not keys,(b,p,u,len(keys))

def hitrows(b):
 for group in pq.ParquetFile('roll/'+b+'.parquet').iter_batches(4096,use_threads=False):
  for h in group.to_pylist():
   yield dict(b=b,hit=1,score=h['score'],g=h['k']+'|'+h['lang'],op=json.loads(h['anchor']),extra=json.loads(h['witness'] or 'null'),**{k:h[k] for k in ('part','unit','fp','a','rule')},end=h['b'])

def passes(bs):
 groups=defaultdict(list);j=0
 for b in bs:
  with gzip.open('index/'+b+'.samples.gz') as f:
   for line in f:
    v,p,u,g,fp,a,end,r,op,extra=json.loads(line);h=groups[g];j+=1
    row=(-v,j,dict(b=b,hit=0,score=0,g=g,op=op,extra=extra,part=p,unit=u,fp=fp,a=a,end=end,rule=r))
    if len(h)<60:heapq.heappush(h,row)
    elif -v>h[0][0]:heapq.heapreplace(h,row)
 return [x for h in groups.values() for v,j,x in sorted(h)]

def more_fps(h):
 w=h['extra'];k=h['g'].split('|')[0]
 if k=='fbref' and h['rule']!='local paragraph':return [a for a,_,_ in w[2]]+([w[3][0]] if w[3] else [])
 if k in ('fbterm','fbduty') and w[1]:return [w[1]]
 return []

def key(h):return hashlib.blake2b(json.dumps(h,sort_keys=True).encode(),digest_size=16).hexdigest()
