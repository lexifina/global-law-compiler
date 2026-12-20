"""proofimp-z3-20261217-0345. Blinded numeric regression review, not a legal gate."""
import sys,json,gzip,hashlib,collections as C,random,itertools,os
from pathlib import Path as P
assert __debug__
H=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda x:(json.dumps(x,separators=(',',':'),sort_keys=True)+'\n').encode()
def put(file,data):
 if P(file).exists():assert P(file).read_bytes()==data,file
 else:
  assert sys.argv[-1]=='stage'
  with open(file,'xb') as f:f.write(data)
def export(file,rows):put(file,gzip.compress(b''.join(map(enc,rows)),mtime=0))
def load(file):return list(map(json.loads,gzip.open(file)))
# Interface to two separate algorithms: no group, metadata, expected outcome or variant class.
# A: compare only the two supplied worked coordinates; B: compare the two event streams.
def sample(case):
 uid,L,H,base,trial,probes=case
 def at(p,x):
  m,a,b=p; left=any(lo<=x<=hi for lo,hi in a);right=any(lo<=x<=hi for lo,hi in b)
  return left!=right if m=='either' else left and not right
 return next((x for x in sorted(probes) if at(base,x)!=at(trial,x)),None)

def sweep(case):
 uid,L,H,base,trial,_=case
 events=C.defaultdict(C.Counter);events[L];events[H+1]
 for j,rule in enumerate([base,trial]):
  for side,cells in enumerate(rule[1:]):
   for u,v in cells:
    events[u][2*j+side]+=1;events[v+1][2*j+side]-=1
 active=C.Counter()
 for x in sorted(events):
  active.update(events[x]);assert min(active.values(),default=0)>=0
  if L<=x<=H:
   flags=[]
   for j,r in enumerate([base,trial]):
    bits=(active[2*j]>0)*2+(active[2*j+1]>0)
    flags.append(bits in ({2} if r[0]=='a_only' else {1,2}))
   if flags[0]!=flags[1]:return x
 return None

def predict(which):
 method={'A':sample,'B':sweep}[which]
 # Read only the test packet, ordered independently for each method. No label source lookup.
 packet=load('blind.gz');assert len(packet)==len({r[0] for r in packet})
 random.Random(which).shuffle(packet)
 calls=[[case[0],method(case)] for case in packet];export('calls'+which+'.gz',calls)
 print(which,len(calls),H(P('calls'+which+'.gz').read_bytes()))

def rules(rule):return [rule['mode'],rule['a'],rule['b']]
def members(p,L,U):
 m,a,b=p
 def unfold(z):return set(itertools.chain.from_iterable(range(u,v+1) for u,v in z))
 A,B=unfold(a),unfold(b)
 return set(range(L,U+1)) & ((A-B) if m=='a_only' else (A^B))
def pack(xs):
 result=[]
 for x in sorted(xs):
  if result and result[-1][1]==x-1:result[-1][1]=x
  else:result.append([x,x])
 return result

def sources():
 assert H(P('../manifest.jsonl').read_bytes())=='caeecc40a4176a08ace02c4bb3fb2c92f637f85565164697a7e1e81dad102737'
 return json.load(gzip.open('../sources.json.gz'))['rows']

def create():
 rng=random.Random(17120345);cases=[];answer=[];repairs=[];keys={}
 for row in sources():
  uid=row['id'];l,h=row['domain'];base=rules(row['rules']);twin=rules(row['twin']['rules']);xx=[x for x,y in row['worked']]
  assert len(xx)==2 and all(l<=x<=h for x in xx)
  m,a,b=base;orig=members(base,l,h);alt=members(twin,l,h)
  assert bool(orig)!=bool(alt);assert all((x in orig)==y for x,y in row['worked'])
  # Opposite cases share a domain and exactly the same probe coordinates, including a real difference.
  xxnew=sorted({x for x in xx if x in (orig^alt)})[:1] or [min(orig^alt)]
  xxnew.append(next((x for x in xx if x!=xxnew[0]),l if xxnew[0]!=l else h))
  xxnew.sort();assert len(set(xxnew))==2 and any(x in (orig^alt) for x in xxnew)
  fixes=[[x,x in orig,x in alt] for x in xxnew];repairs.append([uid,[l,h],xx,fixes])
  # Hold identical and reversed twin pairs in the same split, even across receipts.
  group=H(enc([l,h,sorted([base,twin])]))
  # Group by the original numerical profile as well (transitive closure below).
  key=H(enc([l,h,base]));keys[uid]=[group,key,H(enc([l,h,twin]))]
  # Input-preserving reorder/duplication and an adjacent-cell decomposition.
  dup=[m,a[::-1]+a[:1],b[::-1]+b[:1]]
  split=[m,*[[[x,x] for u,v in side for x in range(u,v+1)] if max(v-u for u,v in side)<60 else [[s,t] for u,v in side for s,t in [(u,(u+v)//2),((u+v)//2+1,v)] if s<=t] for side in (a,b)]]
  # Plant one addition or deletion, always by changing the B set at a point of A.
  left=members(['a_only',a,[]],l,h);right=members(['a_only',b,[]],l,h)
  point=rng.choice(sorted(left));toggle=[m,a,pack(right^{point})]
  caseset=[('unchanged',base),('reorder',dup),('split',split),('opposite',twin),('one-point',toggle),('direction',['either' if m=='a_only' else 'a_only',a,b])]
  for kind,trial in caseset:
   delta=orig^members(trial,l,h)
   if kind in ['unchanged','split','reorder']:assert not delta
   if kind=='opposite':assert delta
   if kind=='one-point':assert delta=={point}
   ticket='%032x'%rng.getrandbits(128);cases.append([ticket,l,h,base,trial,xx]);answer.append([ticket,uid,kind,sorted(delta)])
 # Reserve a deterministic, disjoint confirmation fold by connected profile component.
 parent={}
 def root(x):
  while parent.setdefault(x,x)!=x:x=parent[x]
  return x
 for g,key,t in keys.values():
  u,v=root(key),root(t);parent[max(u,v)]=min(u,v)
 components=sorted({root(key) for g,key,t in keys.values()});rng.shuffle(components)
 hold=set(components[::3]);assert hold and len(hold)<len(components)
 for rec in answer:rec.append('hold' if root(keys[rec[1]][1]) in hold else 'dev')
 rng.shuffle(cases);rng.shuffle(answer)
 export('blind.gz',cases);export('oracle.gz',answer);export('probes.gz',repairs)
 put('plan.txt',('Compare pointwise equality on the same closed integer box; a difference requires a changed coordinate. Count misses, spurious calls, abstentions, bad reasons and correct evidence. Prefer fewer errors on development, retain only if fewer on holdout; no learning. Shared arithmetic components: '+str(len(components))+', confirmation: '+str(len(hold))+'\n').encode())
 print('committed',len(cases),'cases',H(P('oracle.gz').read_bytes()))

def score():
 import csv,io
 data=load('oracle.gz');byid={k[0]:k for k in load('blind.gz')};assert len(data)==len(byid)==271*6
 calls={m:dict(load('calls'+m+'.gz')) for m in 'AB'}
 assert all(set(d)==set(byid) for d in calls.values());t=C.defaultdict(C.Counter);found=set()
 for ticket,uid,kind,diff,fold in data:
  assert ticket not in found;found.add(ticket)
  for m,results in calls.items():
   coord=results[ticket]
   if coord=='abstain':reason='abstention'
   elif coord is None:reason='miss' if diff else 'correct_stable'
   elif not diff:reason='spurious'
   elif coord not in diff:reason='wrong_reason'
   else:reason='correct_change'
   for typ in (kind,'all'):t[fold,m,typ][reason]+=1
   if m=='B' and diff:assert coord==min(diff)
 keys=['correct_stable','correct_change','miss','spurious','wrong_reason','abstention'];buf=io.StringIO();w=csv.writer(buf,delimiter='\t',lineterminator='\n');w.writerow(['fold','method','class']+keys)
 for k,d in sorted(t.items()):w.writerow([*k,*[d[x] for x in keys]])
 for fold in ['dev','hold']:
  errs=[]
  for m in 'AB':
   d=t[fold,m,'all'];errs.append(sum(d[k] for k in keys[2:]));print(fold,m,dict(d))
  assert errs[0]>errs[1]==0
 put('scores.tsv',buf.getvalue().encode())
 # Test saved probes through both algorithms. Coordinates were chosen with knowledge of the twin; not blind.
 n=C.Counter();cases={k[1]:byid[k[0]] for k in data if k[2]=='opposite'}
 for uid,box,old,fixes in load('probes.gz'):
  tok,l,h,base,other,probes=cases[uid];assert box==[l,h] and probes==old
  n['old']+=sample(cases[uid]) is not None
  for x,y,z in fixes:
   for rule,flag in [(base,y),(other,z)]:
    assert (sweep([tok,x,x,rule,['a_only',[],[]],[]]) is not None)==flag
    n['bits']+=1
  assert sample([tok,l,h,base,other,[f[0] for f in fixes]]) is not None;n['new']+=1
 assert n=={'old':39,'new':271,'bits':1084};print('paired probes',dict(n))

if __name__=='__main__':
 mode=sys.argv[1];assert sys.argv[2] in ('stage','check')
 if mode in ('A','B'):predict(mode)
 elif mode=='create':create()
 elif mode=='score':score()
 else:raise ValueError(mode)
