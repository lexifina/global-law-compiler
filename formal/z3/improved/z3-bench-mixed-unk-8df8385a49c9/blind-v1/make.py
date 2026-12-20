"""Construct paired test fixtures from only the ID and three profile fields."""
import hashlib,json,random,sys
from pathlib import Path
R=random.Random(104017122026)
rows=[(x['id'],x['workload']['task'],x['workload']['source'],x['workload']['n'])
      for x in json.loads(Path(sys.argv[1]).read_bytes())['rows']]
assert len(rows)==len(set(r[0] for r in rows))==85
keys=sorted(set(r[1:] for r in rows),key=lambda k:hashlib.sha256(repr(k).encode()).digest())
assert len(keys)==55
held=set()
for task in sorted({k[0] for k in keys}):
    held.update([k for k in keys if k[0]==task][::5])

def pair(t,n,v):
    m=max(5,min(n,48))
    if t=='cycle':
        # Functional path except sink; replace the final arc with a return.
        vs=R.sample(range(m),m)
        clean=list(zip(vs,vs[1:]))
        start=m-2 if v else R.randrange(m-2)
        bad=clean[:-1]+[(vs[-2],vs[start])]
        ok=vs[start:-1]
        d=m
    elif t=='duplicate':
        clean=R.sample(range(-10*m,10*m),m)
        if v: clean[0]=0; clean[1:]=R.sample([i for i in range(-10*m,10*m) if i],m-1)
        i,j=R.sample(range(m),2) if not v else (0,m-1)
        bad=clean.copy(); bad[j]=clean[i]
        ok=[clean[i]]; d=m
    elif t=='gap':
        d=0; clean=[]
        for _ in range(m):
            end=d+R.randrange(2,7); clean.append((d,end)); d=end
        bad=clean.copy()
        j=R.choice([0,m-1]) if v else R.randrange(1,m-1)
        l,h=clean[j]
        bad[j],ok=((l+1,h),[l]) if j==0 else ((l,h-1),[h-1])
    else:
        assert t in ('inject','blocks')
        d=1 if t=='inject' else min(9,m)
        clean=[]
        for _ in range(d):
            cap=R.randrange(1,m+1); clean.append((R.randrange(cap+1),cap))
        j=R.randrange(d); cap=0 if v else R.randrange(1,m+1)
        clean[j]=(cap,cap); bad=clean.copy(); bad[j]=(cap+1,cap); ok=[j]
    if t in ('cycle','gap'):
        R.shuffle(clean); R.shuffle(bad)
    return d,clean,bad,ok

deck=[]; key={}
for uid,t,s,n in rows:
    for v in range(2):
        d,good,bad,ok=pair(t,n,v)
        for payload,accept in ((good,[]),(bad,ok)):
            tag='%032x'%R.getrandbits(128)
            deck.append([tag,t,d,payload]); key[tag]=[uid,t,(t,s,n) in held,v,accept]
assert len(key)==340
R.shuffle(deck)
for path,obj in zip(sys.argv[2:],(deck,key),strict=True):
    with open(path,'x') as out: print(json.dumps(obj,separators=(',',':'),sort_keys=True),file=out)
