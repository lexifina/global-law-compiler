"""Historical output identifiability, not legal evidence.
For the singleton question, retain the closed axis including both endpoints. Adapted from probes_limits2; guard controls after bounds-v1.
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
 expected=[{z[j]} if z[0]!=z[1] and l<=z[j]<=h else set() for j in [0,1]]
 got=[{u for s,t in spans for u in range(s,t+1)} for spans in claim]
 flags=[side for side,u,v in zip('AB',expected,got) if u!=v]
 wrong=any(expected)!=any(got);labels[key]=(tag,flags,wrong)
 return flags,wrong
for i,r,p in zip(ids,rows,records,strict=True):
 assert i==r['id']==p['id'];l,h=r['domain'];a,b=pair(r['rules']);t=pair(r['twin']['rules']);x=r['twin']['x']
 assert 0<=l<h<=10000 and all(l<=u<=h for u in (a,b,*t))
 moved,=[j for j,y in enumerate([a,b]) if y!=t[j]]
 counts['twin_changes_'+'AB'[moved]]+=1
 D=delta(a,b);E=delta(*t);diff=D^E;assert x in diff and len(diff)==2
 probes=dict(r['worked']);assert len(probes)==len(r['worked'])==2 and all(l<=u<=h for u in probes)
 assert all(y==(u in D) for u,y in probes.items()) and bool(D)==p['hit']!=bool(E)
 for j,z in enumerate([(a,b),t]):
  for k,out in enumerate([p['result'],p['historical_twin']]):
   flags,wrong=card(i,'aligned'+str(j) if j==k else 'swapped'+str(j),l,h,z,out)
   assert flags==([] if j==k else ['A','B']) and wrong==(j!=k)
 counts['worked_detects_swap']+=bool(diff&probes.keys());counts['worked_covers_all_changes']+=diff<=probes.keys()
 # Closed, not open. No assumed interior marks, even for a miss. Retain the two worked XORs and global bit.
 n=h-l+1;pos=[u for u,y in probes.items() if y];assert len(pos)==int(bool(D))
 free=set(range(l,h+1))-probes.keys();assert free
 ways=n if not D else 2*len(free)
 # Retain twin unchanged, knowing which side moved and requiring flip at its test coordinate.
 def patch(v):return (v,t[1]) if moved==0 else (t[0],v)
 W={u for u in (r['attack']['example'],r['lift']['w']) if u is not None};assert W<=D
 possible=[];retained=[]
 for v in range(l,h+1):
  if v==t[moved]:continue
  F=delta(*patch(v))
  if bool(F)!=bool(D) or (x in F)==(x in E) or any((u in F)!=y for u,y in probes.items()):continue
  possible.append(v)
  if W<=F:retained.append(v)
 assert (a,b)[moved] in retained
 if D:
  assert t[0]==t[1]==x==pos[0] and set(possible)==free
  alt=(b,a);desc=f'Exchange {a} and {b}. Even the entire XOR table agrees but both directions reverse.'
 else:
  assert possible==[a];u=l if a!=l else h;alt=(u,u)
  desc=f'Both marks can move from {a} to {u} without changing the entire XOR table.'
 assert alt!=(a,b) and delta(*alt)==D
 assert card(i,'xorOnly',l,h,alt,p['result'])==(['A','B'] if D else [],False)
 other=next((patch(v) for v in possible if patch(v)!=(a,b)),None)
 if other:
  assert card(i,'hiddenSide',l,h,other,p['result'])==(['AB'[moved]],False)
  assert len(retained)==1
  desc+=f' With the same twin, {"AB"[moved]} could instead mark {other[moved]}; the worked answers and flip at {x} survive, but do not preserve both stored witness tests.'
 counts['other_pairs']+=ways-1; counts['other_fixed_twin']+=len(possible)-1;counts['other_with_witnesses']+=len(retained)-1
 counts['fixed_twin_ambiguous']+=bool(other); counts['full_support_with_samples']+=D<=set(probes)|W
 # Direct bound deletions, strict substitutions and synthetic controls, holding marks fixed per comparison.
 guards={};counts['implied_orders']+=int(l<=h)+sum(int(z[0][0]<=z[0][1]) for z in (r['rules']['a'],r['rules']['b']))
 def support(u,v,left,right):
  return [[s] if s!=w and (left is None or s>=left) and (right is None or s<=right) else [] for s,w in [(u,v),(v,u)]]
 base=support(a,b,l,h)
 for name,edge,step,delete,strict in [('lower',l,1,(None,h),(l+1,h)),('upper',h,-1,(l,None),(l,h-1))]:
  release=support(a,b,*delete);cut=support(a,b,*strict)
  assert release==base and (cut!=base)==(edge in D) and any(cut)==any(base)
  counts['guard_redundant']+=1;counts['strict_table_changes']+=cut!=base;counts['strict_hit_changes']+=any(cut)!=any(base)
  control=(edge,edge+step);outside=(edge-step,edge-2*step)
  assert support(*control,l,h)==[[edge],[edge+step]] and support(*control,*strict)==[[],[edge+step]]
  assert support(*outside,l,h)==[[],[]] and support(*outside,*delete)==[[outside[0]],[outside[1]]]
  assert card(i,name+'Strict',*strict,(a,b),p['result'])==([s for s,u in zip('AB',base) if edge in u],False)
  assert card(i,name+'Fault',*strict,control,[[[u,u]] for u in control])==(['A'],False)
  guards[name]=dict(deleted=release,strict=cut,boundary=control,outside=outside,
   replay=f'The {name} guard excludes both {outside[0]} and {outside[1]}. Deleting it admits one point on each side.'+ (f' Making it strict loses {edge} on the original pair while keeping a hit.' if edge in D else ''))
 notes.append(dict(id=i,worked_changed=sorted(diff&probes.keys()),all_changed=sorted(diff),witnesses=sorted(W),guards=guards,
  replay=f'At {x}, original {at(x,a,b)}, twin {at(x,*t)} (dash means neither alone). Both swapped results fail.',
  pairs=ways,given_twin=len(possible),given_witnesses=len(retained),alternative=alt,fixed_alternative=other,explanation=desc))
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
