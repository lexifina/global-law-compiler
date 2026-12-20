"""Deterministic blind comparison of code, not admission."""
import subprocess,sys,collections
from shared import data,lines,H,enc,P
assert __debug__
# Unique cards only are evaluated. Keep incidence and shuffle order for per-ID scoring.
def build():
 cards={};labels=[];forms=set()
 for s,m in zip(data('../sources.json')['rows'],lines('../manifest.jsonl'),strict=True):
  i=s['id'];assert i==m['original_id'];st=s['statement'][1]['steps'];p=m['fixed_points'];hit=m['global_results']['original']=='sat'
  split='test' if len(st)>1 else 'development';forms.add((split,enc(st)))
  def add(tag,steps,points,alarm,reason):
   packet=enc([steps,points,alarm]);k=H(packet.encode());assert cards.setdefault(k,packet)==packet
   labels.append([i,split,k,tag,reason])
  add('clean',st,p,hit,[]);add('neutral',st+[dict(yes=[],no=[],otherwise='copy')],p,hit,[])
  add('wrong_alarm',st,p,not hit,['alarm'])
  for x in (0,1):
   q=p.copy();q[x]=[1] if p[x]==[0] else [0] if p[x]==[1] else []
   add('wrong_set'+str(x),st,q,hit,['point'+str(x)])
  # Swapping the answer with the supplied twin changes at least point 1 and the alarm.
  u=m['variants']['suppliedTwin'];pts=plan[u]['expected_fixed_points']
  assert pts[1]!=p[1] and any(len(t)!=1 for t in pts)!=hit
  add('swap',st,pts,not hit,['point'+str(x) for x in (0,1) if p[x]!=pts[x]]+['alarm'])
 assert len(forms)==3 and len(labels)==6*62
 keys=sorted(cards,key=lambda k:H(('1530/recheck/'+k).encode()))
 return keys,(''.join(cards[k]+'\n' for k in keys)).encode(),labels

def collect(mode):
 b=subprocess.check_output([sys.executable,'-I','-B','../../z3-kit-circle-gb-30e21ffd3deb/coverage-v1/reviewer.py',mode],input=deck)
 return b
plan=data('../plan.json');keys,deck,labels=build()
methods=['forward','backward'];payload={mode:collect(mode) for mode in methods}
# Freeze separately before scoring. No label data passed to either process.
pred={mode:dict(zip(keys,map(__import__('json').loads,v.splitlines()),strict=True)) for mode,v in payload.items()}
if sys.argv[1:]==['freeze']:
 print(enc(dict(input=H(deck),shuffled=keys,outputs=pred)));sys.exit()
assert sys.argv[1:]==['score']
assert data('predictions.json')==dict(input=H(deck),shuffled=keys,outputs=pred)
counts=collections.defaultdict(collections.Counter);by=collections.defaultdict(dict)
for i,split,k,tag,expected in labels:
 assert tag not in by[i];by[i][tag]=[k,expected]
 for mode in methods:
  actual=pred[mode][k];c=counts['/'.join((mode,split,tag))]
  c.update(dict(n=1,miss=int(bool(expected) and not actual),false_block=int(bool(actual) and not expected),accurate_reason=int(actual==expected),abstain=int(actual is None)))
assert len(by)==62 and all(v['accurate_reason']==v['n'] for v in counts.values())
print(enc(dict(cases=by,counts=counts,unique_packets=len(keys))))
