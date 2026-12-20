from route7 import *
import wide,tempfile,votes
from pathlib import Path
ops=[];bad=[]
for kind,rows in [('pin',['Refer to article 1.','Refer to article 2.']),('head',['Term means a; Term means b.','Term means a; Name means b.']),('written',['within seven (5) days','within seven (7) days']),('change',['increased from 30% to 28%','increased from 28% to 30%']),('corridor',['from 5 to 2 days','from 2 to 5 days']),('steps',['from 1 to 3 days\n5 to 7 days','from 1 to 3 days\n4 to 7 days']),('year',['1 March 2020, 3 April 202','1 March 2020, 3 April 2021']),('expiry',['by 31 April 2020','by 30 April 2020'])]:
 for i,t in enumerate(rows):
  with tempfile.TemporaryDirectory(dir='.') as d:
   s=wide.Session(Path(d),dict(unit='X',part='national'),None);q=[];s.q=lambda f,c,a,b,op,hit,*args:q.append((f,op,hit))
   if kind=='pin':
    s.graph.index.q=True;graph.joined=lambda *args:[('p0',9,18,t[9:18],'a','p1',['2'],'self','en')]
   s.add(bytes(16),'law','en','a','p0',t,None,0,[],None);s.finish();assert any(f==kind and h==(i==0) for f,o,h in q) and sum(h for f,o,h in q)==1-i,(kind,i,q);ops.extend(o for f,o,h in q);bad.extend(h for f,o,h in q)
print(len(bad),sum(bad));v,stats=votes.vote(ops);assert v==bad;print(stats['cpu'])
