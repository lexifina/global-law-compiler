"""Import dispatcher in memory only. Never invoke serve(), locks or the shared decision ledgers."""
import sys,hashlib,json,time
from pathlib import Path
p=Path("../formal").resolve();sys.path.insert(0,str(p));start=time.process_time()
from frontend import source,arity,fields,expand,lexical
from auto import auto
from route import T,external,plan
from rounds import canaries,controls
links={
 "labels":"fbseq fbchain fbsuffix", "skipped":"fbseq fbchain fbsuffix", "brackets":"fbbr", "pinpoint":"fbref fbmissing fblink fbwalk",
 "figures":"fbfig", "calendar":"fbcal", "weekday":"fbweek", "totals":"fbsum", "bands":"fbband fbgrid", "overlap":"fbband fbgrid", "impossible":"fborder fbguard fbbound fbwindow fbceil fbspan", "clocks":"fbtime fbwindow fbspan", "recursion":"fbwalk", "parallel":"fblang"}
sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest()
r={};s=0;passed=0
for k,t in T.items():
 op=t["op"];a=p/"autoform"/k;tr=a/"translate.py";assert tr.is_file();v=r[k]=dict(op=op,dispatcher=sha(tr),requires=t["requires"],route=plan(k),decision="reader" if op in external else "conditional",partial_symptoms=links.get(k,"").split())
 if op not in external:s+=1
 if k in source:
  m=source[k];v.update(profile=m,docs=arity(k),fields=fields(m))
 if k in lexical:
  try:
   vals=controls(k);lang,twin,plant=canaries[k];cards=[]
   for i,texts in enumerate([twin,plant]):
    q=auto(expand(k,dict(type=k,id="bulk-control-"+str(i),lang=lang,source="direct",texts=texts)))
    assert q["answer"]=="unknown" and "card" in q
    cards.append(q["receipt"])
   assert cards[0]!=cards[1];v.update(controls="fast solver and replay: clean false, plant true; both dispatcher cards stop before approval",receipts=cards);passed+=1
  except Exception as e:v.update(failure=str(e)[:120])
out=dict(map_sha256=sha(p/"map.json"),sources={f.stem:sha(f) for f in p.glob("*.py")},decidable=s,lexical=len(lexical),pairs_ok=passed,partial=len(links),types=r,cpu=time.process_time()-start,note="Related bulk symptoms only. No reader approvals, locks, Z3 or proof credit from these fixtures. Conditional profiles need grounded matched texts plus any extra fields. Unknown is not a pass.")
Path("routes.tmp").write_text(json.dumps(out,indent=1));Path("routes.tmp").replace("routes.json")
print(len(T),s,len(lexical),passed,len(links),[(k,v["failure"]) for k,v in r.items() if "failure" in v],out["cpu"])
