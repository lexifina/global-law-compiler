from test_rules import fixture
from proof_route import audit
from route import lock,canonical,os,sys
import json,time
for k in ('clocks','feasibility','replacement','recursion','labels'):
 while os.getloadavg()[0]>=88:time.sleep(10)
 c=fixture(k);l=lock(c);v=audit(l,False)
 print(canonical(v),flush=True);assert v['answer']=='signal'
 assert audit(c,False)['answer']=='unknown'
 l['readback']='tampered';assert audit(l,False)['answer']=='unknown'
