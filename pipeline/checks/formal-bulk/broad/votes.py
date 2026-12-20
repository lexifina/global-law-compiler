"""Replay arithmetic packets through the theorem-backed checker in one process."""
import os,time,sys,json,subprocess,hashlib,datetime
from pathlib import Path
from collections import Counter

def packet(o,more=None):
 if o[0]!=12:return o
 n=o[1];p=o[2:2+n];live=o[2+n:];assert p==more[1] and len(more[2])==len(p)-1
 if p[-1] in p[:-1]:
  p=p[p.index(p[-1]):];mode=1;start=p[0];end=p[1];live=[]
 else:mode=0;start=p[0];end=p[-1];assert end not in live
 return [12,mode,start,end,len(p)-1,*[v for e in zip(p,p[1:]) for v in e],*range(mode,len(p)-1),*live]

def vote(ops):
 if not ops:return [],{}
 assert all(o and all(type(v) is int for v in o) for o in ops)
 data=''.join(' '.join(map(str,o))+'\n' for o in ops).encode();h=hashlib.sha256(data).hexdigest()
 c=os.times();t=time.perf_counter();p=subprocess.run(['bash','lean.sh'],input=data,capture_output=True,timeout=1800)
 cpu=os.times().children_user+os.times().children_system-c.children_user-c.children_system
 if p.returncode:raise ValueError((p.returncode,len(p.stdout.splitlines()),p.stderr[-300:]))
 out=p.stdout.splitlines();assert len(ops)==len(out) and set(out)<={b'1',b'0'}
 return [v==b'1' for v in out],dict(inputs=len(ops),sha256=h,votes_sha256=hashlib.sha256(p.stdout).hexdigest(),cpu=round(cpu,3),elapsed=round(time.perf_counter()-t,3),replay=hashlib.sha256(Path('Replay.lean').read_bytes()).hexdigest())

def control(k,d):
 if k=='numbering':
  assert d[0]==1==d[1][0];return [[1,*d[1]]]
 if k=='calendar':return [[5,*d]]
 if k=='weekday':
  try:datetime.date(*d[:3]);return [[11,*d]]
  except ValueError:return [[5,*d[:3]]]
 if k=='bands':
  assert d[0][0]==0 and d[-1][1] is None
  r=[[a,b-1 if b is not None else a+1] for a,b in d];assert all(a<=b for a,b in r)
  return [[2,*v,*w] for v,w in zip(r,r[1:])]
 if k=='reference':return [[3,t,*(v for v,live in d['tree'] if live)] for t in d['targets']]
 if k=='circle':return [[14,*map(int,d)]]
 if k=='majority':return [[15,*map(int,d)]]
 raise KeyError(k)

def kit():
 import pyarrow.parquet as pq
 f=Path('../kit/formal/proof_study.parquet');groups=[];ops=[]
 for x in pq.ParquetFile(f).read().to_pylist():
  k=x['test'];d=json.loads(x['locked'])['question']['claim']['data'];os_=control(k,d);groups.append((k,x['split'],not x['expected'],len(ops),len(ops)+len(os_)));ops+=os_
 out,stats=vote(ops);c=Counter()
 for k,split,bad,i,j in groups:
  c[f'{k}/{split}/{int(bad)}/{"match" if bad==any(out[i:j]) else "error"}']+=1
 stats.update(groups=c,source=hashlib.sha256(f.read_bytes()).hexdigest(),n=len(groups));print(stats)
 Path('kit.audit.json').write_text(json.dumps(stats,indent=1)+'\n')
if __name__=='__main__':kit()
