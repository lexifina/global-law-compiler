"""Mask all body words; punctuation, ordinal fields and line starts for structural reading only.
Run in broad or extra ONLY after publish. Never write fragments of source prose.
"""
from raw import *
import time,unicodedata as U
load=lambda p:json.load(open(p))
ver=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
cache=Path("qa/ordinal-cache.json");prev=load(cache) if cache.exists() else {};start=time.process_time()
key="fbchain" if Path.cwd().name=="broad" else "fbsuffix"
receipt=load("qa/current.json")["sha256"];select=load("qa/selection.json");groups=load("qa/languages.json")
over=load("qa/overlay.json")
if over["receipt"]!=receipt:over={}
by={};flags=[];picks=defaultdict(list);stats=Counter()
for line in gzip.open("qa/current.gz"):
 if key.encode() not in line:continue
 h=json.loads(line);g=h["g"];i=h["id"]
 if not g.startswith(key+"|") or groups[g]["machine_gate"]!="machine":continue
 assert i not in by
 if i in over.get("extra",{}):h["file_ok"]=True
 h["approved"]=bool(h["lean_ok"] and not h["err"] and h["file_ok"] and h["cross"]!="conflict")
 by[i]=h
 if h["hit"] and h["approved"]:flags.append(i)
 if i in select[g]:picks[g].append(i)
flags.sort(key=lambda i:(-by[i]["score"],i));todo=defaultdict(lambda:defaultdict(dict));out={}
for i in set(flags[:100]).union(*(v for k,v in picks.items() if k.split("|")[1] in sys.argv[1:])):
 h=by[i];k=ver+":"+i+":"+h["fp"]
 if not h["approved"]:out[i]=None;continue
 if k in prev:out[i]=prev[k];continue
 todo[h["b"]][h["part"],h["unit"]][i]=h

def display(t,h):
 m=h["extra"]
 if key=="fbchain":style,aa,ns,j=m
 else:style,aa=m;ns=h["op"][1:];j=1
 def tag(a):
  z=re.match(r"(?:[0-9٠-٩۰-۹]{1,5}|[ivxlcIVXLC]{2,6}(?!\w)|.)",t[a:],re.S)[0]
  if not(z.isnumeric() or len(z)==1 and z.isalpha() or re.fullmatch(r"[ivxlcIVXLC]{1,6}",z)):z="?"
  prev=t[t.rfind("\n",0,a)+1:a];start=not prev.strip().strip("（([");after=t[a+len(z):a+len(z)+5]
  punct="()[]（）.、。؛:—～–-．"
  pre="".join(x for x in prev[-2:] if x in punct)
  end="".join(x for x in after if x in punct or x.isspace()).strip()[:3]
  return ("^" if start else "~")+pre+z+end
 tags=[tag(v) for v in aa];p,q=aa[j-1:j+1]
 def extra(p,q):
  # Possible intervening markers, only digits, enclosure or one-letter forms.
  r=re.compile(r"(?:^|[;:])\s{0,15}(?:[(（]?([0-9]{1,3}|[a-zA-Z])[)）.–—、]|([①-⑳❶-❿]))",re.M)
  z=[]
  for m in r.finditer(t,p+1,q):
   a=m.start(1) if m[1] else m.start(2)
   if a>p+2:z.append(tag(a))
  return z[:6]
 return [h["g"].split("|")[1],tags,j,ns,extra(p,q),q-p,h["score"],h["act_hash"]]
for b,units in sorted(todo.items()):
 I=index(b);ds={(x["part"],x["unit"]):x for x in rows(b)}
 for (p,u),hs in units.items():
  wanted={h["fp"] for h in hs.values()};rs={r[0]:r for r in facts(b,p,u,wanted,I)};rds,c=rows_for(ds[p,u],rs);stats+=c
  for i,h in hs.items():
   fp=h["fp"];k=ver+":"+i+":"+fp
   if fp not in rds:out[i]=None;continue
   t,_,s,n=rds[fp]
   if s not in MATCH and i not in over.get("extra",{}):out[i]=None;continue
   prev[k]=out[i]=display(t,h)
 temp=cache.with_suffix(".new");temp.write_text(json.dumps(prev,ensure_ascii=False));temp.replace(cache)
 print(b,len(out),round(time.process_time()-start,1),flush=True)
final=dict(receipt=receipt,version=ver,queue_size=len(flags),top=flags[:100],samples={k:select[k] for k in picks if k.split("|")[1] in sys.argv[1:]},rows=out)
path=Path("qa/ordinal.json");temp=path.with_suffix(".new");temp.write_text(json.dumps(final,ensure_ascii=False));temp.replace(path)
print(key,len(flags),Counter(by[i]["g"] for i in flags[:100]),len(out),stats,time.process_time()-start)
