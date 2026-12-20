"""Historical output identifiability, not legal evidence.
For the singleton question, retain the closed axis and even strict interiority.
"""
from pathlib import Path as P
from hashlib import sha256
import collections as C,gzip,json,sys,subprocess
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
sha=lambda b:sha256(b).hexdigest()
def pack(v):return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()
def save(file,data):
 if sys.argv[1]=='stage':
  with open(file,'xb') as f:f.write(data)
 else:assert P(file).read_bytes()==data
rows=json.load(gzip.open('sources.json.gz'))['rows'];records=map(json.loads,P('plain.jsonl').read_bytes().splitlines())
ids=P('ids').read_text().splitlines(); counts=C.Counter();cards={};labels={};notes=[]
def pair(r):
 a=r['a'][0][0];b=r['b'][0][0];assert r==dict(mode='either',a=[[a,a]],b=[[b,b]])
 return a,b
def at(u,a,b):return ('A' if a==u else 'B') if (a==u)!=(b==u) else '-'
def delta(a,b):return set() if a==b else {a,b}
# Transpose input and answers, preserving ids only in a separate key.
def card(i,tag,l,h,z,claim):
 key=sha(pack([i,tag]));assert key not in cards
 cards[key]=[key,[l,h],*[[v,v] for v in z],*claim]
 expected=[{z[j]} if z[0]!=z[1] else set() for j in [0,1]]
 got=[{u for s,t in spans for u in range(s,t+1)} for spans in claim]
 flags=[side for side,u,v in zip('AB',expected,got) if u!=v]
 wrong=any(expected)!=any(got);labels[key]=(tag,flags,wrong)
 return flags,wrong
for i,r,p in zip(ids,rows,records,strict=True):
 assert i==r['id']==p['id'];l,h=r['domain'];a,b=pair(r['rules']);t=pair(r['twin']['rules']);x=r['twin']['x']
 assert l==0 and h<=10000 and l<a<h and l<b<h and a==t[0] and b!=t[1] and l<=t[1]<=h
 D=delta(a,b);E=delta(*t);diff=D^E;assert x in diff and len(diff)==2
 probes=dict(r['worked']);assert len(probes)==len(r['worked'])==2 and set(probes)<=set(range(l,h+1))
 assert all(y==(u in D) for u,y in probes.items())
 assert bool(D)==p['hit']!=bool(E)
 for j,z in enumerate([(a,b),t]):
  for k,out in enumerate([p['result'],p['historical_twin']]):
   flags,wrong=card(i,'aligned'+str(j) if j==k else 'swapped'+str(j),l,h,z,out)
   assert flags==([] if j==k else ['A','B']) and wrong==(j!=k)
 counts['worked_detects_swap']+=bool(diff&probes.keys());counts['worked_covers_all_changes']+=diff<=probes.keys()
 # Inverse question: keep the historical global answer and both worked booleans only.
 # For a miss both marks coincide anywhere; for a hit exactly one probe positive.
 n=h-l-1;pos=[u for u,y in probes.items() if y];assert len(pos)==int(bool(D))
 free=sorted(set(range(l+1,h))-probes.keys());assert free
 ways=n if not D else 2*len(free)
 # Second count retains the known A of the twin and the exact same intervention on B.
 sameA=[v for v in range(l+1,h) if v!=t[1] and (a!=v)==bool(D) and
        all((at(u,a,v)!='-')==y for u,y in probes.items()) and ((at(x,a,v)!='-')!=(x in E))]
 assert b in sameA
 if D:
  assert a==x==pos[0] and b in free and sameA==free
  z=(a,next(v for v in sameA if v!=b));desc=f'B could instead mark {z[1]} with A fixed at {a}; the B-only point moves from {b} to {z[1]}, even with the same supplied twin and flip at {x}.'
  assert card(i,'hiddenB',l,h,z,p['result'])==(['B'],False)
 else:
  assert sameA==[b];u=l+1 if a!=l+1 else l+2;z=(u,u)
  desc=f'Both marks can move from {a} to {u} without changing even the full XOR table. This control does not retain a fixed A from the twin.'
  assert card(i,'commonMove',l,h,z,p['result'])==([],False)
 assert z!=(a,b) and all(l<v<h for v in z) and bool(delta(*z))==bool(D)
 assert all((u in delta(*z))==y for u,y in probes.items()) and ways>1
 # Polarity-stable edit on the nonempty table: exchange A and B labels.
 u,v=(a,b) if D else t;out=p['result'] if D else p['historical_twin']
 assert card(i,'reversed',l,h,(u,v),out[::-1])==(['A','B'],False)
 counts['ambiguous']+=1;counts['ambiguous_even_given_A_and_twin']+=len(sameA)>1
 counts['other_pairs']+=ways-1; counts['other_fixed_A']+=len(sameA)-1
 notes.append(dict(id=i,worked_changed=sorted(diff&probes.keys()),all_changed=sorted(diff),
  replay=f'At {x}, original {at(x,a,b)}, twin {at(x,*t)} (dash means neither alone). Both swapped results fail.',
  pairs=ways,given_A_and_twin=len(sameA),alternative=z,explanation=desc))
save('probes.json.gz',gzip.compress(b''.join(map(pack,notes)),mtime=0))
methods={'boundaries':'d80e696cd0d707a6df2caeb6f3edfd0695151ed849c5a0e3e2aca709305cf4de','bitmap':'4687957d318c10a6a8fe4eb59536a1521472210926c4a4cd51d541989d2a35bb'}
prior=P('../z3-kit-limits-za-12e9b03c29ea/scope-v1')
stream=b''.join(pack(cards[k]) for k in sorted(cards));key=b''.join(pack([k,*labels[k]]) for k in sorted(labels))
answers={};digests={'cards':sha(stream),'key':sha(key)}
for name,pin in methods.items():
 file=prior/(name+'.py');assert sha(file.read_bytes())==pin
 raw=subprocess.check_output([sys.executable,'-B',file],input=stream);digests[name]=sha(raw)
 answers[name]=[json.loads(line) for line in raw.splitlines()]
# Freeze both outputs before checking labels
save('calls.json',pack(digests))
for k,c,d in zip(sorted(cards),answers['boundaries'],answers['bitmap'],strict=True):
 tag,flags,wrong=labels[k];assert c==[k,flags,wrong] and d==[k,flags]
 counts['class:'+tag]+=1;counts['incorrect_tables']+=bool(flags);counts['correct_tables']+=not flags
 counts['missed_if_global_only']+=bool(flags) and not wrong
save('probe_counts.json',pack(counts));print('Probes',dict(counts))
