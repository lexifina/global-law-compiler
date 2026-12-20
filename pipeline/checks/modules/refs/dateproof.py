# Audit final four impossible dates after source screening. No second traversal.
from pilot import *
from stage import red,bad,more,bad_day,badid,stop,safe
import pyarrow as pa,pyarrow.compute as pc
import os,datetime
pa.set_cpu_count(1);pa.set_io_thread_count(1)
s=open('reext.py').read();exec(s[s.index('def keyed'):s.index('verified=set()')]); rr=collections.defaultdict(dict)
changes=set(map(tuple,json.load(open('pilot+broad.changes'))));checks={}
for r in map(json.loads,gzip.open('final.subset.cleared.gz')):
 if r['k']!='nc-01' or r['grade']!='impossible':continue
 key=r['part'],r['unit'];assert key not in changes and not red(r)
 rr[key][r['prov']]=r
for key,req in rr.items():
 if os.getloadavg()[0]>=88:sys.exit('load')
 p=D/paths[key]
 for prov,act,t in keyed(p/'provisions.parquet','prov_id',req,['act_id','text']):
  r=req[prov]; a,b=r['a'],r['b'];w=r['words'];x=r['position'];q=r['evidence']
  assert act==r['act'] and t[a:b]==w and hashlib.blake2s(t.encode(),digest_size=12).hexdigest()==r['sha']
  assert q[x:x+len(w)]==w and t[a-x:a-x+len(q)]==q
  dt=r['why'].split(';')[0];mode=r['why'].split()[-1];assert bad_day(dt) and not bad_day(mode)
  z=r['ctrl'];assert z not in checks
  for f in [stop,more,bad,badid]:assert not f.search(q)
  assert safe(q)
  checks[z]=dict(unit=key[1],act=act,prov=prov,sourcehash=hashlib.sha256(t.encode()).hexdigest(),a=a,b=b,words=w,dt=dt,mode=mode,headinghash=r['header'][3] if r['header'][0]=='agrees' else None)
  print(z,w,dt,mode,r['header'][0])
assert len(checks)==4
json.dump(checks,open('impossible.json','w'),ensure_ascii=False,indent=1)
