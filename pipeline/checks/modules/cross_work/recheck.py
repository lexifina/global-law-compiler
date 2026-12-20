from broad2 import *
import hashlib
k=lambda d:hashlib.blake2s(json.dumps([d[x] for x in ('k','part','unit','act','prov','sha','a','b','words')],ensure_ascii=False).encode(),digest_size=16).digest()
A=collections.Counter();N=collections.Counter();H=collections.Counter();nc=collections.Counter()
for f in sorted(O.glob('s*.gz')):
 while os.getloadavg()[0]>=88:time.sleep(4)
 for x in gzip.open(f):
  d=json.loads(x);A[k(d)]+=1
print('mine',sum(A.values()),len(A),flush=True)
for s in ('pilot','broad'):
 for i,x in enumerate(gzip.open('../types-text/safe/cross.'+s+'.jsonl.gz')):
  if i%10000==0:
   while os.getloadavg()[0]>=88:time.sleep(4)
  d=json.loads(x);t=d['k'];N[t]+=1
  if t=='nc-04':nc[(d['cc'],str(exclude(d)))]+=1
  if exclude(d):continue
  H[t]+=1
  if s=='broad':A[k(d)]-=1
 print(s,dict(H),nc,flush=True);N.clear();H.clear()
print('missing',sum((+A).values()),'extra',sum((-A).values()),flush=True)
