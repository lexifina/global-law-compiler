#!/usr/bin/env python3
"""One JSON document per line. Issue a blind card if approval is missing. No solving the target before lock."""
import sys,json,time
from route import plan,route,lock,canonical,save_lock,T,external
from rounds import prepare,grounded

def auto(q):
 start=time.process_time();d={'answer':'unknown'}
 try:
  if 'candidate' in q:return route(q)
  raw={k:v for k,v in q.items() if k!='approval'};k=raw['type'];d.update(type=k,**plan(k))
  if T[k]['op'] in external:d.update(error=T[k]['requires'])
  else:
   c=prepare(raw) if 'texts' in raw else grounded(raw)
   if 'approval' not in q:d.update(error='send the card, not the proposed fields or answer, to another reader',card=c['reader_card'],receipt=c['receipt'])
   else:
    l=lock(dict(c,approval=q['approval']));save_lock(l);d=route(l);d.update(locked=l)
 except Exception as e:d.update(error=type(e).__name__+': '+str(e)[:200])
 d.update(cpu=round(time.process_time()-start+d.get('child_cpu',0),6))
 return d
if __name__=='__main__':
 for line in sys.stdin:
  try:q=json.loads(line)
  except Exception:q={}
  print(canonical(auto(q)),flush=True)
