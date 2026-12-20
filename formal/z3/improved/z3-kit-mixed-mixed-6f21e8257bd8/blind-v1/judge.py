"""No imports of either reviewer. Exact diagnostic location, not prose credit."""
from collections import Counter,defaultdict
from pathlib import Path as P
import sys,json,hashlib
from holdout1 import fresh
sys.path.insert(0,'../../../../../kit/formal');import schema
assert __debug__
H=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda v:json.dumps(v,sort_keys=True,separators=(',',':')).encode()+b'\n'
commit=json.loads(P('commit.json').read_bytes());assert commit['construction']==H(P('holdout1.py').read_bytes()) and commit['engines']==H(P('PINS').read_bytes())
assert len(commit['outputs'])==2
pred={}
for f,h in commit['outputs'].items():
 raw=P(f).read_bytes();assert H(raw)==h;pred[f]=list(map(json.loads,raw.splitlines()))
packets={};keys={};families=Counter()
for i,s in zip(P('../ids').read_text().splitlines(),map(json.loads,P('../sources.jsonl').read_bytes().splitlines()),strict=True):
 assert s['original_id']==i;t=s['template'];families[t]+=1
 d,n,p,a=fresh(t,int(H(('confirmation:'+i).encode()),16));schema.interval(d)
 assert len(a)==1 and d[0]<=a[0][0]==a[0][1]<=d[1]
 for r,y in [(n,[]),(p,a)]:
  schema.validate(t,r)
  if t=='chain':
   x=d[0]
   for e in r['entries']:assert x==e['when'][0];x=e['when'][1]+1
   assert x==d[1]+1
  b=enc([t,d,r]);z=H(b);assert z not in packets;packets[z]=b;keys[z]=(t,y)
assert len(keys)==466 and H(b''.join(packets[z] for z in sorted(keys)))==commit['packet']
def classify(y,a):
 if a is None:return 'abstain'
 if not y:return 'spurious' if a else 'clean'
 if not a:return 'miss'
 return 'exact_fault_location' if a==y else 'wrong_location'
assert [classify([[1,1]],a) for a in (None,[],[[2,2]],[[1,1]])]==['abstain','miss','wrong_location','exact_fault_location']
assert classify([],[[1,1]])=='spurious' and classify([],[])=='clean'
report={}
for token,results in pred.items():
 stats=defaultdict(lambda:Counter(dict.fromkeys('abstain spurious miss wrong_location exact_fault_location clean'.split(),0)))
 for z,a in zip(sorted(keys),results,strict=True):
  t,y=keys[z];stats[t][classify(y,a)]+=1
 for t,n in families.items():assert stats[t]['exact_fault_location']==stats[t]['clean']==n
 report[token]=stats
sys.stdout.buffer.write(enc(report))
