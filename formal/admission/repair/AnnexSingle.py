from pathlib import Path
from hashlib import sha256
import json
from collections import Counter
assert __debug__
def unseal(f,h):
 b=Path(f).read_bytes();assert sha256(b).hexdigest()==h;return json.loads(b)
a=unseal('AnnexRead.json','6626f36595ca3b0d2ef2b8c7eaadba3d1a4a5d40c5378766d39286f10f375c6c')['anchors']
z=unseal('../standard/challengeAnnex.json','89223935cc9eecd0d7fa542ef1b8fe9c28561d226baf2183499c3b05e623918b')
people={};cut={}
for i,r in enumerate(a):
 if r['role']=='member row':
  name=a[i+1]['value'];assert name not in people;people[name]=a[i+2]['value']
 if r['role']=='threshold row':
  k=a[i+2]['value'];assert k not in cut;cut[k]=a[i+3]['value']
assert len(a)==138 and len(people)==28 and len(cut)==2 and all(type(x)is int for x in (*people.values(),*cut,*cut.values()))
assert type(z['test_decimal'])is int and z['test_decimal']==5
p=10**z['test_decimal'];c=Counter();n=Counter();rows=[];b=lost=goal=0
for j,r in enumerate(z['sets'],1):
 m=r['copies'];t=r['percent'];s=r['rows'];assert type(m)is int and m>0 and type(t)is int and len(set(s))==len(s)
 y=sum(people[name]for name in s);win=y>=cut[t];q=m if win else -m
 c.update({k:q for k in s});n[t,win]+=m
 goal+=t*q;lost+=0 if win else m;b+=m*(p*t if win else 1-p*t)
 rows.append([j,t,m,y,cut[t],y-cut[t],q])
assert len(rows)==28 and set(c)==set(people) and len(set(c.values()))==1
k,=set(c.values());actual=k*100*p
assert goal*p+lost==b and b>actual
print('index label copies population cutoff difference signed_copies')
for r in rows:print(*r)
print('copies',dict(n));print('per column',k,'net target factor',goal,'strict penalty',lost)
print('required >=',b,'fixed',actual,'impossible by',b-actual)
