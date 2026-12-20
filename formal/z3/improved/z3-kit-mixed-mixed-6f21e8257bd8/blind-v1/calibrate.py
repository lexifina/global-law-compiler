"""Two pre-existing algorithms, isolated processes, same hidden-key group."""
import hashlib,json,subprocess,sys
from collections import Counter,defaultdict
from pathlib import Path as P
from holdout1 import fresh
sys.path.insert(0,'../../../../../kit/formal');import schema
assert __debug__ and sys.argv[1:] in (['--create'],[])
H=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda obj:json.dumps(obj,sort_keys=True,separators=(',',':')).encode()+b'\n'
def save(path,b):
 if sys.argv[1:]:
  with open(path,'xb') as out:out.write(b)
 else:assert P(path).read_bytes()==b
assert H(P('../SHA256SUMS').read_bytes())=='71eca334f3d8863b7643a97bad549c0314962657cb671de2f6d7b1172314347f'
assert H(P('../typed-v1/SHA256SUMS').read_bytes())=='be1e616f63745959f3e8600cf830d3aba9f7c31a5df34ad94afda774e3a94852'
ids=P('../ids').read_text().splitlines();assert len(set(ids))==len(ids)==233
records=lambda path:map(json.loads,P('../'+path+'.jsonl').read_bytes().splitlines())
packets={};key=[];byid={};seen=set()
def add(i,t,label,d,r,expected):
 schema.interval(d);schema.validate(t,r)
 if t=='chain':
  a=d[0]
  for lo,hi in sorted(e['when'] for e in r['entries']):assert lo==a;a=hi+1
  assert a==d[1]+1
 b=enc([t,d,r]);z=H(b)
 assert packets.setdefault(z,b)==b
 if label.startswith('heldout'):
  assert z not in seen;seen.add(z)
 key.append([i,t,label,z,expected]);return z
for i,s,c in zip(ids,records('sources'),records('challenges'),strict=True):
 assert i==s['original_id']==c['original_id'];t=s['template'];d=s['domain'];links={}
 for k in ['base','twin','extra']:
  r=s['rules' if k=='base' else k]
  if r is not None:links[k]=add(i,t,k,d,r,c['ranges'][k])
 d,a,b,target=fresh(t,int(H(('0610:'+i).encode()),16))
 links['negative']=add(i,t,'heldout_negative',d,a,[]);links['positive']=add(i,t,'heldout_positive',d,b,target)
 byid[i]=dict(original_id=i,family=t,inputs=links,expected_positive=target,status='complete')
assert len(seen)==466 and len(key)==946
assert seen.isdisjoint(z for i,t,k,z,y in key if not k.startswith('heldout'))
# Deduplicate without revealing repetition, drop identity and kind of trial; order by content digest.
order=sorted(packets);wire=b''.join(packets[z] for z in order)
answers={}
for engine in ('runs','cuts'):
 p=subprocess.run([sys.executable,'-I','-B','panel1.py',engine],input=wire,stdout=subprocess.PIPE,check=True,timeout=25)
 answers[engine]=list(map(json.loads,p.stdout.splitlines()));assert len(answers[engine])==len(order)
# The grader sees only anonymized predictions; the engine mapping is added after counting.
sealed=dict(sorted((H(('blind-0610-'+e).encode())[:12],e) for e in answers))
def score(pair):
 truth,guess=pair
 return ('tp' if guess else 'fn') if truth else ('fp' if guess else 'tn')
def grade(pred):
 tab=defaultdict(Counter);res=[]
 for i,t,k,z,y in key:
  a=pred[z];g='new' if k.startswith('heldout') else 'original';v=score((y,a))
  tab[g][v]+=1;tab[g]['range_errors']+=int(y!=a)
  res.append((i,k,v,y==a))
 return tab,res
for expected,outcome in [(1,'tp'),(0,'tn')]:
 assert score((expected,expected))==outcome
assert score((1,0))=='fn' and score((0,1))=='fp'
report={};labels={}
for token,name in sealed.items():
 pred=dict(zip(order,answers[name],strict=True));tab,marks=grade(pred)
 report[token]=dict(counts=tab,commitment=H(enc(pred)))
 for i,k,v,exact in marks:
  byid[i].setdefault('marks',{}).setdefault(token,{})[k]=v
  assert exact and v in ('tp','tn')
 # Grade a swapped submission and a same-sign displaced endpoint: neither can pass as perfect.
 wrong=dict(pred)
 for b in byid.values():
  n=b['inputs']['negative'];p=b['inputs']['positive'];wrong[n],wrong[p]=pred[p],pred[n]
 bad=grade(wrong)[0]['new'];assert bad==dict(fp=233,fn=233,range_errors=466)
 wrong=dict(pred)
 for b in byid.values():
  p=b['inputs']['positive'];x=pred[p][0][0];wrong[p]=[[x+1,x+1]]
 assert grade(wrong)[0]['new']==dict(tp=233,tn=233,range_errors=233)
assert len(report)==2
summary=dict(n=len(key),distinct=len(order),packet_sha=H(wire),key_sha=H(enc(key)),reviews=report,unseal=sealed,decision='tie: retain both for cross-check')
save('marks.jsonl',b''.join(map(enc,byid.values())));save('panel.json',enc(summary));print(enc(summary).decode().strip())
