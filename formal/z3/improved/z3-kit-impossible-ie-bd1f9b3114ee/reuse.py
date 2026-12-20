"""Within-batch reuse candidates only; never merge readings."""
from collections import defaultdict,Counter
from pathlib import Path
import sys,json,gzip
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
rows=json.load(gzip.open('sources.json.gz'))['rows']
def keys(r):
    l,h=r['domain'];a,b=r['rules']['rows']
    reflected=lambda p:(h-p[1],h-p[0])
    norm=lambda p:(p[0]-l,p[1]-l)
    return ((l,h,tuple(a),tuple(b)),(l,h,*sorted([tuple(a),tuple(b)])),
            (h-l,*min(sorted([f(a),f(b)]) for f in [norm,reflected])))
index=defaultdict(list)
for r in rows:
    for i,k in enumerate(keys(r)):index[i,k].append(r['id'])
counts=Counter();out=[]
for r in rows:
    label='none';peer=None
    for i,k in enumerate(keys(r)):
        ids=sorted(set(index[i,k])-{r['id']})
        if ids:
            label=['exact','row permutation','isometry with possible permutation'][i];peer=ids[0];break
    counts[label]+=1
    out.append(dict(id=r['id'],nearest=peer,relation=label))
data=''.join(json.dumps(x,sort_keys=True)+'\n' for x in out)
if sys.argv[1]=='stage':
    with open('reuse.jsonl','x') as f:f.write(data)
else:assert Path('reuse.jsonl').read_bytes()==data.encode()
print('numeric peer classes',dict(counts))
