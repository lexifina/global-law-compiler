from cut import pairs,drop
from joint_guard import more,bad
import json,gzip
D=json.load(open('send.json'));P={(d['part'],d['cc'],d['prov']):i for i,d in enumerate(D)}
for src,cc,id,la,lb,x,y in pairs():
 k=src,cc,id
 if k in P:
  i=P[k];s=x+'\n'+y
  for r in (more,bad):
   for m in r.finditer(s):print(i,s[max(0,m.start()-20):m.end()+25]);
for j in map(json.loads,gzip.open('lang.gz')):
 a,b=j['a'],j['b'];k='pair',a['cc'],a['prov_id']+'|'+b['prov_id']
 if k in P:print(P[k],a['unit'],a['act_id'],b['act_id'],a['part'])
for i in (0,26,27,28,29):print(D[i]['tag'],D[i]['title'][:100])
