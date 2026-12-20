"""Two label-blind checks, one packet per line. No original or answer key."""
import sys,json
sys.path.insert(0,'.')
from shared import functions,program,enc
mode=sys.argv[1];assert mode in ('forward','backward')
f=functions('validate.py',[mode],{'program':program} if mode=='forward' else {})[mode]
for raw in sys.stdin:
 steps,claim,alarm=json.loads(raw);actual=f(steps)
 reasons=['point'+str(x) for x in (0,1) if list(actual[x])!=claim[x]]
 if any(len(s)!=1 for s in actual)!=alarm:reasons.append('alarm')
 print(enc(reasons))
