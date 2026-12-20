from pathlib import Path
import gzip,random,heapq,json
from collections import Counter,defaultdict
from graph import Index,cstat
import rules as R,route7
inputs=[str(q) for q in Path('kit').rglob('*') if q.is_file() and q.suffix in ('.json','.py')]
def register(r):
 for j,(k,n,m) in enumerate([('pin','Literal pointer and parsed locator','tree'),('head','Duplicate initial unquoted term','tree'),('written','Word and digits for time unit','script'),('change','Strict announced direction','script'),('corridor','Integer span with trailing measure','script'),('steps','Neighbouring measured spans','script'),('year','Civil-year width against another date','script'),('expiry','Calendar day in cut-off expression','script')]):
  r.reg('fb'+k,n,1<<j,'*',m+' Lean',n);r.registry['fb'+k].update(input='policy projection, labels and citation join',version='7.0')
def compact(o):return json.dumps(o,separators=(',',':'),ensure_ascii=False)+'\n'
class Session:
 files=['facts.gz','sample.gz','tree_faults.gz']
 def __init__(self,p,x,src):
  self.p=p;self.x=x;self.stream=gzip.open(p/self.files[0],'wt',compresslevel=1)
  self.faults=gzip.open(p/self.files[2],'wt',compresslevel=1);self.fcts=Counter();self.n=Counter();self.gates=Counter();self.scored=Counter();self.hits=[];self.samples=defaultdict(list);self.rand=random.Random(x['unit']+x['part']);self.idx=0
  self.graph=route7.Sites(x,src);self.skip=Counter();self.features=Counter();self.last={};self.lref=set();self.signals=Counter();self.visited=set();self.lastq={}
 def feature(self,name,c):
  fp=c[0]
  if self.last.get(name)==fp:return
  self.last[name]=fp
  if name=='ref':
   if fp in self.lref:return
   self.lref.add(fp)
  self.features[name+'|'+c[2]]+=1
 def q(self,f,c,a,b,op,bad,rule,score=6,more=None):
  fp,k,l,act,prov,url=c;z='fb'+f;g=z+'|'+l;self.n[g]+=1
  if self.lastq.get(g)!=fp:
   if f not in ('pin',) or (g,fp) not in self.visited:self.scored[g]+=1
   if f in ('pin',):self.visited.add((g,fp))
   self.lastq[g]=fp
  if f=='locus' and a==0:raise ValueError('initial')
  stub=[g,fp,a,b,rule,op,more]
  if bad:
   self.hits.append(R.h(z,a,b,rule,op,score,fp=fp,level=k,lang=l,act=act,prov=prov,words=None,url=url,witness=more));return
  h=self.samples[g];v=self.rand.getrandbits(63);self.idx+=1
  if len(h)<60:heapq.heappush(h,(-v,self.idx,stub))
  elif -v>h[0][0]:heapq.heapreplace(h,(-v,self.idx,stub))
 def add(self,key,k,l,act,i,t,url,seq,path,label):
  fp=key.hex();c=fp,k,l,act,i,url;F=[];g=self.graph
  g.add(self,c,t,path,F);self.fcts['provision']+=1
  if F:self.fcts.update(r[0] for r in F)
  self.stream.write(compact([fp,k,l,act,i,seq,path,None,None,F]))
 def finish(self):
  self.graph.read(self);self.stream.close();self.faults.close()
  with gzip.open(self.p/self.files[1],'wt') as f:
   for rows in self.samples.values():
    for v,i,row in rows:f.write(compact([-v,*row]))
  return self.hits
 def stats(self):return dict(scored=self.scored,questions=self.n,facts=self.fcts,features=self.features,abstain=self.skip)
