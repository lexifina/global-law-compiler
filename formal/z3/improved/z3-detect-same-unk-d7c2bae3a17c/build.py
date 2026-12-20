"""reconstruct and compare, or stage exclusively."""
from inputs import *
from attack import audit,panel,widths
from collections import Counter,defaultdict
import os

def make():
 b,lemmas=panel.plan();assert P('panel.smt2').read_bytes()==b
 ans=P('panel.out').read_text().splitlines()
 for z,v in zip(lemmas,ans,strict=True):assert v==z['expect'];z['observed']=v
 f=fixtures();first={};regions=defaultdict(lambda:defaultdict(list));out=[];ms=[]
 for q,a in official():
  ev,m=audit(q,a,f[q['id']],first,regions);out.append(ev);ms.append(m)
 cache={};panels={};counts={}
 for name,group in sorted(regions.items()):
  panels[name]={};counts[name]={}
  for w in widths:
   rows=group[str(w)];key=(w,tuple(sorted(set(rows))))
   if key not in cache:cache[key]=panel.choose(1<<w,rows)
   panels[name][w]=cache[key];counts[name][w]=dict(Counter(rows))
 assert all(z['min_rows']==4 for g in panels.values() for z in g.values())
 pairs={t:{tuple(e['background']) for e in out if t in e['id']}for t in ('dev','test')}
 summary=dict(items=len(ms),unsat=sum(e['flag'] for e in out),ordered=len(pairs['dev']|pairs['test']),symmetric=len(first),
  overlap=len(pairs['dev']&pairs['test']),overlap_symmetric=len(set(map(lambda t:tuple(sorted(t)),pairs['dev'])) & set(map(lambda t:tuple(sorted(t)),pairs['test']))),
  decisions=Counter(m['action']for m in ms),panels_cached=len(cache),width_responses=counts)
 data=dict(labels=panel.LABELS,panels=panels,stream_sha256=H(b),output_sha256=H(P('panel.out').read_bytes()),idx=lemmas)
 def lines(xs):return b''.join(wire(x)+b'\n' for x in xs)
 return {'evidence.jsonl':lines(out),'panels.json':wire(data)+b'\n','summary.json':wire(summary)+b'\n','manifest.jsonl':lines(ms)}

if __name__=='__main__':
 mode,=sys.argv[1:];assert mode in ('check','stage')
 for name,data in make().items():
  p=P(name)
  if mode=='stage':
   if name=='manifest.jsonl':assert not p.exists();p=P(name+'.stage')
   with p.open('xb')as stream:stream.write(data)
  else:assert p.read_bytes()==data,p
 print(mode,'126 rows; 8 cached answers; manifest',H(data))
