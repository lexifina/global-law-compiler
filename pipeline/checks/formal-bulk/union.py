"""Recompute union only for complete common draws. No additive estimate."""
from pathlib import Path
import json,os,sys,runpy,hashlib
save=lambda p,d:Path(p+".tmp").write_text(json.dumps(d))+0 and Path(p+".tmp").replace(p)
if len(sys.argv)>1:
 assert Path.cwd().name in ("extra","literal")
 sys.path.insert(0,os.getcwd())
 d=runpy.run_path("post.py")
 v={k:{i:sorted(z) for i,z in d[k].items()} for k in ("obs","question")};v["version"]=d["version"]
 save("qa/union.json",v);sys.exit(0)
os.chdir("broad");sys.path.insert(0,"blind");import rate as r
A={i:s for i,s in r.labels()[0].items() if "X" not in s};deck=r.get("deck.json");j=r.get("joins.json");N=len(deck)
assert j["counts"]["V2"]==j["counts"]["V3"]==N==663
layers={k:json.load(open("../"+k+"/qa/union.json")) for k in ("extra","literal")}
C=dict(r.classes,fbsuffix="L",fbwindow="R",fbbound="R",fbalias="D",fbspan="T",fbceil="R",fbusage="D")
obs={};base={};qs={};features={};versions={}
for l,z in layers.items():
 assert len(z["obs"])==len(z["question"])==N
 v=hashlib.sha256(Path("../"+l+"/post.py").read_bytes()).hexdigest()[:14];assert v==z["version"];versions[l]=v
def label(Q):return {C[x] for x in Q if x in C}|({"T"} if "fbwindow" in Q else set())
for i in A:
 row=deck[i-1];idx=str(i);Q=set(row["questions"])|set(j["questions"].get(idx,[]));base[i]=label(Q);F=set(row["feature"])
 for z in layers.values():Q.update(z["question"][idx]);F.update(z["obs"][idx])
 qs[i]=label(Q);features[i]=F
stats=lambda panel:{x:r.conf(A,panel,x) for x in r.types}
res=dict(pre=stats(base),post=stats(qs),post_features=stats(features),classes=C,versions=versions,note="Union BEFORE accuracy filters on frozen short-clause panel (pre V2/V3; post incl tuned V4/V5; fbwindow counts for time and bounds). At least one scored question in family, not necessarily same instance, not proof of coverage of all related meanings. Positive agreement is not fact accuracy. Small samples.")
save("blind/union.json",res);print("union",{x:(res["pre"][x]["recall"],res["post"][x]["recall"]) for x in r.types})
