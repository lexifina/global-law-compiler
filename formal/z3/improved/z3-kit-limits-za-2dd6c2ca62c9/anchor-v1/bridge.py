"""replay emitted assertions against real panel cards."""
from pathlib import Path as P
import json,gzip,collections,re,sys,operator
sys.path.append('../../tools')
from share_window1 import wire,H
from anchor_cells1 import program
assert __debug__ and sys.argv[1:] in [['stage'],['check']]
f=P('../fiber-v1'); db=program(); raw=P('cells.smt2').read_bytes();ans=P('cells.out').read_bytes()
assert db.data.encode()==raw and H(raw)=='52dfbd3ee2ca12405d915986f4942ea94eaf73ee6dc025eec6ad5b248480c22f'
assert db.answers()==ans and H(ans)=='4f472932a9ca6a68fda48d3193fdcc448e9eeb0744310194ed75aeaed69c77f3'
solver='1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5'
assert H((f/'manifest.jsonl').read_bytes())=='723dc9b37508f477fb930ff765c27038d7c156512d0194f4af870caeb1be74cb'
assert H(P('../../tools/share_window1.py').read_bytes())=='e8c43abe0feca437488f4b2979b7a3466becd6919277a156cb796d1579f92df4'
# Closed interpreter, no eval. Pull test order and stack directly from SMT-LIB.
ops={'+':sum,'and':all,'=':lambda a:operator.eq(*a),'not':lambda a:operator.not_(*a),'>=':lambda a:operator.ge(*a),'<=':lambda a:operator.le(*a)}
def parse(line):
 stack=[[]]
 for w in re.findall(r'[()]|[^()\s]+',line):
  if w=='(':stack.append([])
  elif w==')': node=stack.pop();stack[-1].append(node)
  else:stack[-1].append(w)
 assert len(stack)==1 and len(stack[0])==1
 return stack[0][0]
def expr(z,d):
 if type(z)==str:return int(z) if z.isdigit() else d[z]
 return ops[z[0]]([expr(c,d) for c in z[1:]])
levels=[];tests=[];names=[]
for line in raw.decode().splitlines():
 op,*a=parse(line)
 if op=='push':levels.append([])
 elif op=='pop':levels.pop()
 elif op=='assert':levels[-1].append(a[0])
 elif op=='declare-const':names.append(a[0]);assert a[1]=='Int'
 elif op=='check-sat':tests.append(levels[-1]);base=levels[0];assert len(levels)==2
 else:assert op=='set-logic'
assert not levels and len(tests)==11 and tests[0]==[]
keys=json.load(open(f/'key.json')); notes={r['id']:r for r in map(json.loads,open(f/'evidence.jsonl'))}
counts=collections.Counter();results=collections.defaultdict(dict);seen=set()
for card,(token,lost) in zip(map(json.loads,gzip.open(f/'deck.gz')),map(json.loads,gzip.open(f/'probe.gz')),strict=True):
 t,l,h,z,w=card;assert t==token and t not in seen;seen.add(t);i,kind,change=keys[t];r=notes[i];k=r['split_index'];x,y=r['private']
 assert x!=y and l<=x<=h and l<=y<=h and z[k]==[[[x,x]],[[y,y]]] and z[1-k]==[[[x,x]],[[x,x]]]
 d=dict.fromkeys(names,0);d['n']=h-l-1
 target=True; mass=0; sizes=[]
 for j,p in ((k,'s'),(1-k,'e')):
  a,b=[{v for left,right in side for v in range(max(l,left),min(h,right)+1)} for side in w[j]]
  for v in range(l,h+1):d[p+('x' if v==x else 'y' if v==y else 'r')+str(int(v in a))+str(int(v in b))]+=1
  target &= (a=={x} and b==({y} if j==k else {x})); mass+=len(a);sizes.extend([len(a),len(b)])
 assert target==(not change)==(not lost) and all(expr(c,d) for c in base)
 ok=[all(expr(c,d) for c in body) for body in tests]
 assert ok[:4]==[True,target,False,False] and not ok[9]
 assert ok[4]==(change and sizes==[1]*4 and not (set(lost)&{'0','1'}))
 assert ok[5:9]==[lost==[term] for term in [str(k),str(1-k),'mass','anchor']]
 assert ok[10]==(lost==['mass'] and mass==3)
 counts.update(j for j,v in enumerate(ok) if v)
 assert kind not in results[i];results[i][kind]=[j for j,v in enumerate(ok) if v]
assert seen==set(keys) and len(seen)==4692
ids=P('../ids').read_text().splitlines();assert sorted(results)==ids and len(ids)==391
sat={k for k,v in enumerate(ans.splitlines()) if v==b'sat'};assert set(counts)==sat
for i in ids:
 row=results[i]; assert len(row)==12 and set(sum(row.values(),[]))==sat
 assert 4 in row['anchor'] and 10 in row['mass'] and 1 in row['clean']
 for j,name in enumerate(['split','equal','mass','anchor'],5):assert j in row[name]
def emit(name,b):
 if sys.argv[1]=='check':assert P(name).read_bytes()==b
 else:
  with open(name,'xb') as f:f.write(b)
emit('replay.jsonl',b''.join(wire(dict(id=i,tests_by_card=results[i]))+b'\n' for i in ids))
emit('cache.json',wire(dict(normalized=db.db,users=len(ids),stream=H(raw),output=H(ans),solver=solver,compiler=H(P('anchor_cells1.py').read_bytes()),witnesses=counts))+b'\n')
print('users',len(ids),'cards',len(seen),'SAT matches by zero-based index',sorted(counts.items()))
