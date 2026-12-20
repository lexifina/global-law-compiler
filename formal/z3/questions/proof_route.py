"""Offline third vote. Only on accepted locks, never on raw candidate data."""
import os,re,json,time
from pathlib import Path
from route import require,T,root,canonical,digest,open_lock,typecheck

# Hard ceilings, in addition to the solver CPU limits. Not claims of feasibility.
def choose(k,r):
 op=T[k]['op'];a=typecheck(op,r);z=sum(map(len,r));n=sum(len(t) for row in r for t in row)
 require(__debug__ and len(r)<=4096 and z<=5000 and n<=15000,'proof front end bound')
 if op=='sat':return 'trace or assignment'
 if op in ('reach','cycle','diff'):return 'path or cut' if op=='reach' else 'cycle or ranking' if op=='cycle' else 'negative cycle or schedule'
 return 'reflection'

def offline(k,r,limit=6):
 from kernel_vote import batch
 m=choose(k,r);op=T[k]['op']
 st=time.process_time()
 if op=='sat':
  from sat_trace import certify
  v=certify(typecheck(op,r),limit)
 elif op in ('reach','cycle','diff'):
  from path_vote import vote
  v=vote(op,r,limit)
 else:
  votes,s=batch([(k,r)],limit)
  s['stats']=s.pop('steps');v=dict(s,bit=votes[0])
 # Account imports and include CPU of all proof subprocesses exactly once.
 return dict(v,method=m,limit_per_process=limit,cpu=round(time.process_time()-st+sum(x['cpu'] for x in v['stats']),6))

def audit(lock,record=True):
 from route import route
 start=time.process_time();v={};d={};res=dict(answer='unknown',utc=time.strftime('%FT%TZ',time.gmtime()))
 try:
  require('candidate' in lock and 'sha256' in lock,'audit requires frozen lock')
  c=open_lock(lock);k=c['type'];r=c['rows'];res.update(type=k,scope=c['purpose'],sha256=lock['sha256'],readback=lock['readback'],rows=digest([k,r]))
  d=route(lock,record);res.update(normal=d['answer'],method=choose(k,r),legal='not adjudicated')
  require(type(d.get('check_result'))==bool and d['sha256']==res['sha256'],'ordinary vote failed')
  v=offline(k,r);res.update(kernel=v)
  require(v['bit'] is d['check_result'],'kernel vote unavailable or differs')
  res['answer']=d['answer']
 except Exception as e:res['error']=type(e).__name__+': '+str(e)[:160]
 res['cpu']=round(time.process_time()-start+d.get('child_cpu',0)+sum(x['cpu'] for x in v.get('stats',[])),6)
 if record:
  with (root/'proofs.jsonl').open('a') as f:f.write(canonical(res)+'\n')
 return res
