"""Read-only incremental join against the original blinded IDs. No claim of independence for tuned layers."""
from collections import defaultdict,Counter
import hashlib,os,sys,time,json
from pathlib import Path
sys.path.extend(["..","../broad/blind"])
import table,rate,extra
rate.root=Path("../confirm").resolve();base=Path.cwd(); os.chdir("../broad"); A,_=rate.labels();A={i:s for i,s in A.items() if "X" not in s}
ids=rate.get("keys.json");deck=rate.get("deck.json");j=rate.get("joins.json")
os.chdir(base); version=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:14]
path=Path("../confirm/extra-cache.json");cache=json.load(path.open()) if path.exists() else {};keys=defaultdict(dict)
for i,(_,_,b,p,u,fp) in enumerate(ids,1):keys[b,p,u][fp]=i
s=Counter();obs={};question={}
def store(p,d):
 q=p.with_suffix(".tmp");q.write_text(json.dumps(d));q.replace(p)
def decode(f):
 z=set();q=set();n=0
 for k,*rest in f:
  if k=="L":z.add("L");q.add("fbsuffix")
  if k=="V":z.add("R")
  if k=="T":z.add("T")
  if k=="J":q.add("fbwindow" if rest[-1] in extra.DUR else "fbbound")
  if k=="D":z.add("D");n+=1
 if 2<=n<=150:q.add("fbalias")
 return sorted(z),sorted(q)
for b in table.parts():
 I=table.index(b);V={(x["part"],x["unit"]):x["version"] for x in table.rows(b)}
 for (B,p,u),K in keys.items():
  if b!=B:continue
  sig=str([version,b,p,u,I[p,u],V[p,u],sorted(K)])
  if sig not in cache:
   cache[sig]={fp:decode(F) for fp,*_,F in table.facts(B,p,u,None,I) if fp in K};s["scans"]+=1
  for fp,i in K.items():
   z,q=cache[sig].get(fp,([],[]));obs[i]=set(z);question[i]=set(q)
  s["checked"]+=len(K)
 if s["scans"]:store(path,cache)
assert len(ids)==len(question)
r={'question':{i:sorted(z) for i,z in question.items()},'feature':{i:sorted(z) for i,z in obs.items()},'version':version,'joined':len(question)}
store(Path('../confirm/extra.json'),r);print(s,time.process_time())
