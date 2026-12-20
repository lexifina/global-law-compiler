from offline import records,hydrate,Ask
from box import *
import time

def assess():
 calls=Counter();steps=Counter();families=Counter();ns=Counter();n=0;elapsed=0
 for i,z,d in records():
  p=hydrate(d);bg=[f for _,f,o in p.bg]
  def check(r,fs):
   nonlocal elapsed
   start=time.perf_counter();v,m=grid(p,fs);elapsed+=time.perf_counter()-start
   calls[v]+=1;steps[v]+=m
   assert v in ('unknown',r['result']),(v,r['result'],i)
   return v!='unknown'
  check(d['background'],bg)
  for r in d['questions']:
   n+=1;q=Ask(**r['question']);js=r['background_indices'];b=[bg[j]for j in js];test=[e for l,e in q.test]
   ok=[check(r['slice'],b),check(r['positive'],b+test),check(r['negative'],b+[NOT(q.f)])]
   for j,l in enumerate(q.remove):ok.append(check(r[f'without_definition{j}'],[bg[t] for t in js if p.bg[t][0]!=l]+test))
   for k,v in [('contrast',q.contrast),('live',q.controls)]:
    for j,(l,f) in enumerate(v):ok.append(check(r[k+str(j)],b+[f]))
   families[q.kind.split(':')[0],all(ok)]+=1
   if r['signal']:ns[q.kind.split(':')[0],all(ok)]+=1
 print(n,calls,steps,families,ns,elapsed);assert n==168 and sum(calls.values())==1312
if __name__=='__main__':assess()
