"""Control and end-to-end test. Never run using unreviewed cards."""
from bank import *
import subprocess as sp,sys,resource

def trial(k=None):
 t=time.process_time();child=lambda:sum(resource.getrusage(resource.RUSAGE_CHILDREN)[:2]);u=child()
 run=[sys.executable,'-B',f'autoform/{k}/translate.py' if k else 'frontend.py']
 keys=[k] if k else list(T);ps=[];ds=[]
 for j in keys:
  ps.extend(map(canonical,readset(j,'examples')));ds.extend(readset(j,'worked'))
 tests=['null','{"type":{}}','{"type":"both","type":"both"}', '"not an object"', '{','NaN',canonical(dict(candidate=dict(purpose='fixture',type=k or 'both')))]
 for j in keys:
  if j not in source:continue
  for q in readset(j,'examples'):
   if 'raw' not in q:continue
   z=q.copy();del z['approval'];ps.append(canonical(z));ds.append(dict(answer='unknown',card=True,receipt=q['approval']['receipt']))
   if k:tests.append(canonical(readset('reservation' if 'reservation' in T else 'spelling','examples')[0]))
   for d in [dict(proxy='open'),dict(docs=q['raw']['docs'][:-1]),dict(approval=q['approval']),dict(type='open')]:tests.append(canonical(dict(q,raw=dict(q['raw'],**d))))
   break
 a=sp.run(run,input='\n'.join(ps+tests)+'\n',text=True,stdout=sp.PIPE,check=True,timeout=240)
 outputs=[json.loads(x) for x in a.stdout.split('\n') if x];assert len(outputs)==len(ps)+len(tests)
 for d,x in zip(ds,outputs):
  if d.get('card'):assert x['receipt']==d['receipt'] and 'locked' not in x and x['card']
  for h in ['answer','sha256','readback','check_result','method','scope']:
   if h in d:assert x[h]==d[h],(d,h,x.get('error'))
  if 'sha256' in d:assert x['locked']['sha256']==d['sha256']
 for x in outputs[len(ps):]:assert x['answer']=='unknown' and 'error' in x and not {'card','locked'}&x.keys()
 print(k,len(ds)-5*len(keys),'cards',len(tests),'invalid',collections.Counter(x['answer'] for x in outputs[:5*len(keys)]),'cpu_s',round(time.process_time()+child()-t-u,5),'process_peak_kb',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
if __name__=='__main__':
 for k in ['fine','skipped','judgment',None]:trial(k)
