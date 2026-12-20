import json,hashlib,re
from num2 import compare
from gaps import gap
I={'h33/28/al','h33/38/al','civil/9/hr','civil/11/al','374:3'}
Z={d['id']:d for d in map(json.loads,open('core.jsonl')) if d['id'] in I};Z.update({d['id']:d for d in json.load(open('w13extra.json')) if d['id'] in I});assert set(Z)==I
R={};
for i,d in Z.items():
 a,b=[d[k]['text'] for k in 'ab'];assert not compare(a,b) and not gap(a,b)
 R[i]=dict(a=hashlib.sha256(a.encode()).hexdigest(),b=hashlib.sha256(b.encode()).hexdigest(),caught=False)
print('known leads',len(R),'none detected');
V={d['n']:d['verdict'] for d in json.load(open('verdict.json'))};A={d['id']:V[n] for n,d in enumerate(json.load(open('alerts.json'))) if n in V};B={d['id'] for d in json.load(open('modal0.json'))};print('overlap',len(set(A)&B),'core4',set(A)&I,'modal4',B&I);assert not set(A)&B and not set(A)&I
json.dump(R,open('recallpairs.json','w'))
