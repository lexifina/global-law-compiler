"""Plain independent replay of the new diagnostics."""
import gzip,json,hashlib,sys,itertools as I,collections as C
from pathlib import Path as P
sys.path.insert(0,'../tools')
import runmatch1 as lib
assert __debug__
def sha(x):return hashlib.sha256(x).hexdigest()
# All labelled permutations, not interval partitions. Repeated strings and ties.
stats=C.Counter()
for n in range(1,7):
 for a in I.product((0,1),repeat=n):
  candidates=C.defaultdict(list)
  for pi in I.permutations(range(n)):
   b=tuple(a[i] for i in pi)
   count=len({0}|{j for j in range(1,n) if pi[j-1]+1!=pi[j]})
   candidates[b].append((count,pi))
  for b,poss in candidates.items():
   stats['binary_pairs']+=1
   if a==b:assert min(poss)[0]==1 and lib.status(a,b)=='identical';continue
   best=min(poss)[0];solutions={pi for k,pi in poss if k==best}
   k,W=lib.cuts(a,b,n);assert k==best and set(map(tuple,W))==solutions and len(W)==len(solutions)
   stats['ambiguous']+=len(W)>1
   if best>4:
    try:lib.cuts(a,b,4)
    except ValueError:stats['budget_refusal']+=1
    else:raise AssertionError
# Check index-to-boundary evidence and optima. Recreate each run with slices.
cache=json.load(open('order.json'));assert cache['receipt']==sha(P('order.out').read_bytes())
blocks=P('order.smt2').read_bytes().split(b'(reset)');assert blocks[0]==b''
assert [sha(b'(reset)'+b) for b in blocks[1:]]==sorted(cache['proofs'])
src=json.load(gzip.open('sources.json.gz'))['rows'];ids=json.load(open('ids.json'));assert ids==P('ids').read_text().splitlines()
for i,r,o,p in zip(ids,src,map(json.loads,gzip.open('positions.jsonl.gz')),map(json.loads,open('plain.jsonl')),strict=True):
 assert i==r['id']==o['id']==p['id'] and p['hit']==o['hit']
 if o['state']=='unlocated':assert 'L018' in r['quality']['original'];stats['no_address']+=1;continue
 sides=[]
 for j,side in enumerate(('left','right')):
  d=o[side];f=r[('doc','second')[j]];assert d['file']==f['file']
  raw=(P('/data/lint')/f['file']).read_bytes();assert sha(raw)==d['sha']==f['sha'];t=d['tokens']
  words=[];start=0
  for tok in t:
   a,b=tok['start'],tok['end'];v=raw[a:b]
   assert 0<=start<=a<b<=len(raw) and (not start or start<a) and not any(48<=c<=57 for c in raw[start:a]);start=b
   assert sha(v)==tok['sha'] and v.isdigit() and v.decode()==tok['lexeme'];words.append(v)
  assert not any(48<=c<=57 for c in raw[start:]);idx=d['index']
  assert len(raw[:t[idx]['start']].decode())==d['char'] and int(words[idx])==p['args'][2+2*j]
  sides.append(words);stats['verified_tokens']+=len(words);stats['wrong_if_byte_offset']+=t[idx]['start']!=d['char']
 x,y=sides;expected='identical' if x==y else 'reorder' if sorted(x)==sorted(y) else 'different counts';assert expected==o['state']
 if expected!='reorder':continue
 z=cache['proofs'][o['problem']];w=z['solver_witness'];pieces=[]
 for j,k in enumerate(w):
  if not j or k!=w[j-1]+1:pieces.append([k,k+1])
  else:pieces[-1][1]+=1
 assert len(pieces)==z['minimum'] and sum([x[s:e] for s,e in pieces],[])==y and sorted(w)==list(range(len(x)))
 assert z['strictly_better']==z['alternative']=='unsat';stats['reorders']+=1
print('Replay',dict(stats))
