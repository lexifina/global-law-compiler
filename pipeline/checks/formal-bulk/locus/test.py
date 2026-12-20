from route6 import *
import wide,tempfile
from pathlib import Path
from types import SimpleNamespace
import votes
ops=[];bad=[]
for i,rows in enumerate([['They wait within −1 day.'],['They wait within 1 day.'],['We have been going going home.'],['We have been going green now.'],['Limit: < 0 kg'],['Limit: < 1 kg'],['The “agency” as defined in this Act.'],['The “agency” as defined in this Act.','The “agency” means an entity.'],['Refer to section 2(3).','(1) text\n(2) text\n(4) text\n(5) text\n(6) text'],['Refer to section 2(3).','(1) text\n(2) text\n(3) text\n(4) text\n(5) text\n(6) text']]):
 with tempfile.TemporaryDirectory(dir='.') as d:
  s=wide.Session(Path(d),dict(unit='A',part='national'),None);q=[];s.q=lambda f,c,a,b,op,bad,*args:q.append((f,op,bad))
  if i>=8:
   s.graph.index.q=True;graph.joined=lambda *args:[('p0',9,21,'section 2(3)','a','p1',['2','3'],'self','en')]
  for n,t in enumerate(rows):s.add(bytes([n])*16,'law','en','a','p'+str(n),t,None,n,['sec:'+str(n+1)],None)
  s.finish();assert len(q)==1 and q[0][-1]==(i%2==0),(i,q);ops.append(q[0][1]);bad.append(q[0][2])
print(len(bad),sum(bad));v,stats=votes.vote(ops);assert v==bad;print(stats['cpu'])
