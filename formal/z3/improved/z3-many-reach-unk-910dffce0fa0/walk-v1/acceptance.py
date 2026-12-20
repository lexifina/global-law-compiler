"""Run with python3 -B from sealed group; no writes.
Tests historical output, source bindings, scopes, replacement IDs, clean vs planted graph changes.
Two blinded algorithms, not independent human readers or an admission receipt.
"""
import hashlib as H,json,collections as C,random,pathlib
P=pathlib.Path
def sha(b):return H.sha256(b).hexdigest()
def read(f):return list(map(json.loads,P(f+'.jsonl').read_bytes().splitlines()))
def digest(x):return sha(json.dumps(x,separators=(',',':')).encode())
assert __debug__ and sha(P('manifest.jsonl').read_bytes())=='47857dea509b25ac32466cd0d88392d105e7cfa066172248f9f1993710c3f72e'
assert sha(P('ids').read_bytes())=='910dffce0fa0677b8ee631567fbf71b581e37abf2167104b2a3f9066aa07a78c'
M=read('manifest');S=read('scores');D=read('many');R=P('many.jsonl').read_bytes(); L=R.splitlines(True)
assert len(D)==198 and len(S)==len(M)==154
assert [m['original_id'] for m in M]==P('ids').read_text().splitlines()==[s['id'] for s in S]
assert set(m['original_id'] for m in M)=={'many.jsonl:'+str(i) for i,row in enumerate(D) if row['m']!='walk'}
G={}
for n in [4,20,100,500,2000,8000]:
 G['chain',n]=[(i-1,i) for i in range(1,n)];G['fork',n]=[(i>>1,i) for i in range(1,n)]
for c in json.load(open('sizes.json')):
 names={};e=[]
 for a,b in c['edges']:
  if a==b:continue
  edge=names.setdefault(a,len(names)),names.setdefault(b,len(names))
  if edge not in e:e.append(edge)
 G[c['cc'],len(names)]=e
W={(x['name'],x['n'],x['mode']):i for i,x in enumerate(D) if x['m']=='walk'}
assert len(W)==44 and len(G)==22
A=C.defaultdict(list); bymethod=C.Counter(); certs={(tuple(x['graph']),tuple(x['query'])):x for x in read('certificates')}
assert len(certs)==622
tested=set(); vectors={}; missing=returned=0
for m,s in zip(M,S):
 g=tuple(m['graph']);a,n=g; i=int(m['original_id'].split(':')[1]);key=tuple(m['plain_key']);j=W[key];raw=D[i];w=D[j];qs=m['queries']; span=m['source_span']; k=m['method']
 assert g==key[:2] and [raw[x] for x in ['name','n','mode']]==list(key) and raw['m']==k
 assert span['start']==sum(map(len,L[:i])) and R[span['start']:span['end']]==L[i]
 assert (span['full_sha256'],span['sha256'])==(sha(R),sha(L[i]))
 assert raw['hash']==m['source_hash']==digest([k,*key,G[g],qs]);assert w['hash']==digest(['walk',*key,G[g],qs])
 assert m['action']=='retire' and m['status']=='retired_plain' and m['new_id'] is None and m['why'] and m['change']
 assert all(m['gates'][f]==s[f] for f in ('failed','strength','verified','remaining')) and len(s['failed'])==13
 assert m['points']==s['points'] and m['before_q']==s['q']==m['after_q']==0 and not any([s['excellent'],m['excellent_before'],m['excellent_after']])
 assert m['benchmark']=={x:raw[x] for x in ('ys','rc')}
 bits=[certs[g,tuple(q)]['reachable'] for q in qs]; assert w['rc']==0 and bits==w['ys']
 if raw['rc']==0:assert bits==raw['ys'];returned+=len(bits)
 else:assert raw['rc']==-24 and raw['ys']==[None]*len(bits);missing+=len(bits)
 tested.update((g,tuple(q)) for q in qs);A[g].append((i,k,j,raw['rc'])); bymethod[k,raw['rc']]+=1
 assert vectors.setdefault(key,qs)==qs
assert tested==set(certs) and (missing,returned,len(vectors))==(74,1880,44)
for g,items in A.items():
 items.sort(); base=items[0][2]; assert [i-base for i,k,j,rc in items]==[1,2,3,4,6,7,8]
 assert [k for i,k,j,rc in items]==['quantify','eager','sparse','lazy','rebuild','incremental','cores']
 assert all(j==base+(5 if i-base>5 else 0) for i,k,j,rc in items)
 print(*g,base,base+5,'unknown:',[i for i,k,j,rc in items if rc])
print('methods',bymethod)
# Blind graph tests: no fault label, expected sign, path or result passed to either method.
# A: reverse reachability. B: forward fixed point via an agenda of activated vertices.
def reverse(n,E,s,t):
 pred=C.defaultdict(set)
 for x,y in E:pred[y].add(x)
 todo=[t];seen=set()
 while todo:
  v=todo.pop()
  if s==v:return True
  if v not in seen:seen.add(v);todo.extend(pred[v]-seen)
 return False
def forward(n,E,s,t):
 rules=[[] for _ in range(n)]
 for u,v in E:rules[u].append(v)
 true=bytearray(n);true[s]=1;fifo=C.deque([s])
 while fifo:
  for w in rules[fifo.popleft()]:
   if not true[w]:true[w]=1;fifo.append(w)
 return bool(true[t])
# Keep only keys, not a copy of the edge sets. A clean twin receives edge reversal of order
# plus equivalent loops; fault isolates a source or explicitly implies the destination.
trials=[(g,p,f) for g,p in tested for f in (0,1)];trials.sort();random.Random(910).shuffle(trials)
def data():
 for g,(s,t),f in trials:
  assert s!=t
  E=G[g][::-1]+[(s,s),(t,t)]
  if f:
   if certs[g,(s,t)]['reachable']:E=[e for e in E if e[0]!=s]
   else:E.append((s,t))
  yield g[1],E,s,t
X=[reverse(*u) for u in data()];Y=[forward(*u) for u in data()]
for alg,res in [('reverse',X),('forward',Y)]:
 counts=C.Counter()
 for (g,p,f),result in zip(trials,res):counts[f,result!=certs[g,p]['reachable']]+=1
 assert counts=={(0,False):622,(1,True):622};print(alg,'622/622 faults; 0/622 false alarms')
print('COMPLETE:',len(M),'retired,',len(W),'exact replacements;',len(tested),'triples double tested')
