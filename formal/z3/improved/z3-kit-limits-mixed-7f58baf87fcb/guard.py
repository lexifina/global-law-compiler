"""proofimp-z3-20261217-1740. Only this group."""
import calendar,collections,copy,gzip,hashlib,json,re
from pathlib import Path as P
if not __debug__:raise RuntimeError("assertions required")
b=P("../tools/gate-sweep1.py").read_bytes()
assert hashlib.sha256(b).hexdigest()=="1ed3ba2d744357c27ecf46fcfe442a12883818db7c0a503adc5fe13ea0d522e2"
s=b.decode();exec(s[s.index("def match("):s.index("index={")])
ids=P("ids").read_text().splitlines();assert ids==json.load(open("ids.json"))
index={i:n for n,i in enumerate(ids)};controls=collections.Counter()
def items(path):return [json.loads(x) for x in open(path+".jsonl")]
quality=items("official");reduced={q["id"]:q for q in quality}
assert len(ids)==len(index)==len(reduced)==len(quality)==52
months=collections.Counter();para=collections.Counter();shape=collections.Counter()
for i,m,r,p in zip(ids,items("manifest"),json.load(gzip.open("sources.json.gz"))["rows"],items("plain"),strict=True):
 q=reduced[i];match(m,q,i);plant(m,q,i)
 assert r["id"]==p["id"]==i and r["quality"]==q
 x=r["question"];a,b=[x["rules"][k] for k in "ab"];T=r["twin"]["rules"]
 if r["unit"]=="day of month":
  y,mo=map(int,re.match(r"(\d{4})-(\d\d),",x["scope"]).groups());h=calendar.monthrange(y,mo)[1]
  assert x["domain"]==[1,h];months[h]+=1
  j=a[0][0];assert a==[[j,j]] and b==[[j-1,j-1]] and T==dict(a=[[j+1,j+1]],b=b,mode="either")
  assert [w["x"] for w in x["decided"]]==[j,j+1]
 elif r["unit"]=="paragraph number":
  k=len(b);para[r["cc"]]+=1
  assert b==[[v,v] for v in range(1,k+1)]
  assert x["domain"]==[1,k+1+int(bool(p["result"]))]
  assert [w["x"] for w in x["decided"]]==[1,2]
  for u in [k,k+1]:
   for h in [k+1,k+2]:
    shape[(h==k+2)==any(u==j and all(j!=v for v,_ in b) for j in range(1,h+1))]+=1
assert months=={31:25,30:14} and para=={"ke":4,"sg":2,"tz":6} and shape=={True:24,False:24}
assert len(controls)==5 and set(controls.values())=={52}
print("guard",dict(controls),"calendar",dict(months),"paragraph",dict(para),"length prediction",dict(shape))
