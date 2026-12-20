"""Run malformed proof attempts on the two population certificates."""
import json,subprocess,copy
from popcert import instances
from ptguard import match, originals

batch=[];exp=[];tested=0
for x,r in zip(instances(), originals(), strict=True):
 x=json.loads(json.dumps(x));match(x,r)
 def mutate(path,val,badmatch=False):
  global tested
  z=copy.deepcopy(x);h=z
  for k in path[:-1]:h=h[k]
  h[path[-1]]=val;assert x!=z
  if badmatch:
   try:match(z,r)
   except AssertionError:tested+=1
   else:raise AssertionError(path)
  else:match(z,r)
  if path[0] not in ('labels','core'):
   batch.append(z);exp.append('UNVERIFIED')
 batch.append(x);exp.append('CLOSED')
 mutate(['labels',0],'other',True);mutate(['core'],'?',True)
 mutate(['inputs',x['labels'].index('seats'),1,0,1],250,True)
 mutate(['derivations',0,0,1,0,1],10000)
 mutate(['derivations',0,1,1],[])
 mutate(['derivations',0,1,0,0,1,0],0)
 mutate(['derivations',0,1,0,0,0,0],-10000)
 mutate(['derivations',0,1,0,0,1,1,0,1],999)
 mutate(['derivations',0,1,0,0,1,1],x['derivations'][0][1][0][0][1][1]+[[9999,1]])
 mutate(['final'],[]);mutate(['final',0,1],-1)
 mutate(['final',0,1],1+x['final'][0][1]);mutate(['final'],x['final']+[[0,0]])
 mutate(['final'],x['final']+[[999,1]])
res=subprocess.run(['bash','round.sh'],input=''.join(json.dumps(x)+'\n'for x in batch),text=True,capture_output=True)
ans=[s.split()[0]for s in res.stdout.splitlines()if s.startswith(('CLOSED ','UNVERIFIED '))]
assert res.returncode==1 and ans==exp,(ans,exp,res.stderr[:200])
print('matched',ans.count('CLOSED'),'Lean refusals',ans.count('UNVERIFIED'),'SMT alignment refusals',tested)
