"""Reference validator; no shared encoding imports. Keys read only here after CALLS."""
from pathlib import Path as P
import collections as C,gzip,hashlib,itertools as I,json
assert __debug__
wire=lambda x:json.dumps(x,separators=(',',':'),sort_keys=True).encode()
sha=lambda x:hashlib.sha256(wire(x)).hexdigest()
S=lambda f:map(json.loads,gzip.open(f))
meta=list(map(json.loads,open('evidence.jsonl')));byid={r['id']:r for r in meta};keys=json.load(open('key.json'))
assert len(meta)==len(byid)==391
rows={r['id']:r for r in json.load(gzip.open('../sources.json.gz'))['rows']};assert rows.keys()==byid.keys()

def search(n):
 # Over every 4-tuple of subsets. By permutation of ticks, set x=0,y=1.
 U=list(range(1<<n));D=C.Counter();counts=C.Counter()
 for a,b,c,d in I.product(U,repeat=4):
  s=(a&~b,b&~a)==(1,2);e=c==d;m=a.bit_count()+c.bit_count()==2;p=bool(c&1)
  assert (s and e and m and p)==((a,b,c,d)==(1,2,1,1))
  if s and e:
   counts['directed']+=1;counts['linked_A']+=a==c;counts['all_sizes']+=all(t.bit_count()==1 for t in (a,b,c,d))
  D[s,e,m,p]+=1
 assert counts==dict(directed=1<<(2*n-2),linked_A=1<<(n-2),all_sizes=n)
 # Each observation indispensable with other three present.
 for i in range(4):assert D[tuple(j!=i for j in range(4))]
 return len(U)**4
finite=sum(search(n) for n in (3,4,5))

def image(z):return [[{p for a,b in side for p in range(a,b+1) if l<=p<=h} for side in pair] for pair in z]
def directed(pair):a,b=pair;return a-b,b-a
stats=C.Counter();cards=set();folds={};total=C.Counter();classes=C.defaultdict(C.Counter);ids=C.defaultdict(set);unseen={}
for test,Cpred,Ppred in zip(*map(S,('deck.gz','sizes.gz','probe.gz')),strict=True):
 t,l,h,a,b=test;i,kind,flag=keys[t];r=byid[i];s=rows[i];k=r['split_index'];x,y=r['private'];assert k in (0,1)
 assert t==sha(['z3-2005',kind,i])==Cpred[0]==Ppred[0] and t not in cards and [l,h]==s['domain'];cards.add(t)
 assert a==[[w[u] for u in 'ab'] for w in [s['rules'],s['twin']['rules']]]
 z=image(a);w=image(b);assert z[k]==[{x},{y}] and z[1-k]==[{x},{x}]
 assert (z!=w)==flag
 f=sha([l,h,sorted([x,y])]);part='hold' if int(f,16)%3==0 else 'dev';folds[f]=part;ids[part].add(i)
 errs=[str(j) for j in range(2) if directed(z[j])!=directed(w[j])];size=[len(u) for pair in w for u in pair]
 assert Cpred[1]==errs+['sizes']*int(size!=[1]*4)
 assert Ppred[1]==errs+['mass']*int(size[0]+size[2]!=2)+['anchor']*int(x not in w[1-k][0])
 assert bool(Ppred[1])==flag
 if kind in r['drops_split_first']:
  assert r['drops_split_first'][kind]==[b[k],b[1-k]]
  assert Ppred[1]==[{'split':str(k),'equal':str(1-k)}.get(kind,kind)];stats['necessary']+=1
 if not errs:
  for X,hit in s['worked']:assert hit==(sum(X in g for g in w[0])==1)
  assert sum(s['twin']['x'] in g for g in w[k])==1 and directed(w[1-k])==(set(),set())
  if flag:stats['changed_hidden']+=1
 if kind=='anchor':
  assert w[1-k]==[{y},{y}] and w[k]==z[k];assert r['equal_singleton_alternatives']==h-l
  stats['equal_relocations']+=h-l;stats['unlinked_free_ticks']+=2*(h-l)
 if kind=='balanced':assert size[2*k:2*k+2]==[2,2] and size[2-2*k:4-2*k]==[0,0]
 for name,pred in [('C',Cpred),('P',Ppred)]:
  v=('T' if flag==bool(pred[1]) else 'F')+('P' if pred[1] else 'N');label=f'{part}:{name}:{v}'
  total[label]+=1;classes[kind][label]+=1
assert keys.keys()==cards and len(cards)==391*12 and len(classes)==12 and all(sum(c.values())==782 for c in classes.values())
assert stats['necessary']==4*391 and stats['equal_relocations']==json.load(open('counts.json'))['equal_alternatives']
for part in ['dev','hold']:
 assert total[part+':C:FN'] and not total[part+':P:FN'] and not total[part+':P:FP']
print(wire(dict(calls=total,by_class=classes,checks=stats,enumerated=finite,folds=C.Counter(folds.values()),rows={p:len(u) for p,u in ids.items()},cards=len(cards),reason_errors=0,abstain=0)).decode())
