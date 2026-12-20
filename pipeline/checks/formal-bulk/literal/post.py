"""Read-only incremental join against the original blinded IDs. No claim of independence for tuned layers."""
from collections import defaultdict,Counter
import hashlib,os,sys,time,json
from pathlib import Path
sys.path.extend(["..","../broad/blind"])
import table,rate,extra
base=Path.cwd(); os.chdir("../broad"); A,_=rate.labels();A={i:s for i,s in A.items() if "X" not in s}
ids=rate.get("keys.json");deck=rate.get("deck.json");j=rate.get("joins.json")
os.chdir(base); version=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:14]
path=Path("qa/post-cache.json");cache=json.load(path.open()) if path.exists() else {};keys=defaultdict(dict)
for i,(_,_,b,p,u,fp) in enumerate(ids,1):keys[b,p,u][fp]=i
s=Counter();obs={};question={}
def store(p,d):
 q=p.with_suffix(".tmp");q.write_text(json.dumps(d));q.replace(p)
def decode(f):
 z=set();q=set()
 for k,*rest in f:
  if k=='D':z.add('D')
  if k=='A':
   timed=rest[-2]!='person';z.add('T' if timed else 'R')
   if rest[-1] not in ('gt','ge'):q.add('fbspan' if timed else 'fbceil')
 return sorted(z),sorted(q)
def retrieve(b,p,u,K,I):
 hits={}
 for fp,key,*vals in table.facts(b,p,u,None,I):
  if fp=='U' and key in K:hits.setdefault(key,([],[]))[1].append('fbusage')
  elif fp in K:hits[fp]=decode(vals[-1])
 return hits
for b in table.parts():
 I=table.index(b);V={(x["part"],x["unit"]):x["version"] for x in table.rows(b)}
 for (B,p,u),K in keys.items():
  if b!=B:continue
  sig=str([version,b,p,u,I[p,u],V[p,u],sorted(K)])
  if sig not in cache:
   cache[sig]=retrieve(b,p,u,K,I);s["scans"]+=1
  for fp,i in K.items():
   z,q=cache[sig].get(fp,([],[]));obs[i]=set(z);question[i]=set(q)
  s["checked"]+=len(K)
 if s["scans"]:store(path,cache)
res=dict(status=s,joined=j["counts"],version=version,note="Post hoc tuning panel, not a fresh blind draw; questions are pre-accuracy-gate. OR requires one question of that family on a provision. Not necessarily the instance the reader saw.")
if len(obs)==len(ids):
 def union(i):return set(deck[i-1]["questions"])|set(j["questions"].get(str(i),()))|question[i]
 res["features"]={x:rate.conf(A,{i:s|set(deck[i-1]["feature"]) for i,s in obs.items()},x) for x in rate.types}
 c={"fbspan":"T","fbceil":"R","fbusage":"D"}
 res["additional"]={k:rate.conf(A,{i:{x} for i,q in question.items() if k in q},x) for k,x in c.items()}
store(Path("qa/post.json"),res);print(s,time.process_time(),res.get("OR"))
