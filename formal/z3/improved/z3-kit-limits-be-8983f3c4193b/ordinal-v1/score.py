# only after blind.sha commitment
from pathlib import Path as P
import sys,hashlib,json,gzip,collections,subprocess as sp
assert __debug__ and hashlib.sha256(P('blind.sha').read_bytes()).hexdigest()=='fff6f4828cae3aeb219aa10b099b671245afd296637207fa90feab5cbd02bf36'
sp.run(['sha256sum','--quiet','-c','blind.sha'],check=True)
key=sp.check_output([sys.executable,'-IB','freeze.py','reveal'])
assert hashlib.sha256(key).hexdigest()==json.loads(P('key.sha').read_bytes())
labels=list(map(json.loads,key.splitlines()));assert len(labels)==798
parts={};wins=[];print('split\tmethod\tcase\tn\tmiss\tspurious\tabstain\texact_set')
for part in ['discovery','confirmation']:
 members={i for k,i,side,s,name,expect,h in labels if s==part};assert len(members)==36
 assert not set(parts).intersection(members);parts.update(dict.fromkeys(members,part))
 results=[]
 for method in ['spot','stream']:
  calls=dict(map(json.loads,gzip.open(method+'.gz')));assert len(calls)==798
  stats=collections.defaultdict(lambda:[0]*5)
  for k,i,side,s,name,expect,h in labels:
   if s!=part:continue
   pred=calls[k];assert pred is None or pred==sorted(set(pred))
   v=[1,int(pred==[] and bool(expect)),int(bool(pred) and expect==[]),int(pred==None),int(pred==expect)]
   for cat in (name,'total'):stats[cat]=[x+y for x,y in zip(stats[cat],v)]
  for cat in sorted(stats):print(part,method,cat,*stats[cat],sep='\t')
  n,m,f,a,e=stats['total'];results.append(((m+f+a,n-e),method))
 results.sort();wins.append(results[0][1] if results[0][0]<results[1][0] else 'none')
print('both splits:',wins[0] if wins[0]==wins[1] else 'none')
