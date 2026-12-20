from freeze import *
import plain,challenges
import collections as C
import pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
H=lambda s:hashlib.sha256(s.encode()).hexdigest()
def read():
 d=load("frozen.json");assert inputs()==d["inputs"]
 assert len(ids)==len(d["scores"])
 scores={v["id"]:v for v in d["scores"]};assert set(ids)==scores.keys()
 src={p:(W/p).read_text().splitlines() for p in set(i.split(":")[0] for i in ids)}
 raw={p+":"+s.split()[1]:s for p,ss in src.items() for s in ss if s.startswith("theorem q_")}
 assert raw.keys()==scores.keys()
 rows=pq.read_table(A,filters=[("id","in",ids)],use_threads=False).to_pylist();assert len(rows)==len(ids)
 E={r["id"]:json.loads(r["evidence"]) for r in rows};assert E.keys()==raw.keys()
 routes=[v for v in load(T) if v["id"] in E];assert len(routes)==102
 routes={v["id"]:v for v in routes};assert len(routes)==102
 for r in rows:
  i=r["id"];e=E[i];p,n=i.split(":");ss=src[p];a=e["attacks"];v=scores[i];s=r["statement"]
  assert r["grade"]==("archive" if "L009" in r["codes"] else "test") and v["family"]=="tests" and v["kind"]=="lean" and not v["excellent"] and v["q"]==0
  assert e["id"]==a["id"]==i and p==e["path"] and n==e["name"] and e["sha"]==sha(W/p)
  assert e["statement"]==s and e["proof"]=="by\n  apply checked; decide +kernel"
  pos=e["line"]-1
  assert ss[pos:pos+3]==["theorem "+n+" "+s+" := by","  apply checked; decide +kernel","#print axioms "+n]
  assert sum(n in t for t in ss)==2 and e["proof_uses_by_short_name"]==0
  assert not a["hyp"] and not a["remove"] and not e["necessity"] and a["clean"] and not a["sign"]
  assert {"Juris."+e["key"],"checked","verifiedClaim"}<=set(a["deps"])
  assert r["codes"].split()==v["original"]==v["remaining"]
  assert s==E[e["canonical"]]["statement"] and (i!=e["canonical"])==("L009" in v["remaining"])
  isControl=p=="formal/Control.lean";assert (i in routes)==isControl==("L003" in v["remaining"])
  if isControl:assert routes[i]["kernel"]==e["key"]
  k,args,b=plain.parse(s);assert k==e["key"].split("_")[0]
  assert (e["lineage"]["id"].endswith("1") if isControl else e["lineage"]["edited"])==b
  e.update(reader=r["reader"],key0=k,codes=v["remaining"],args=args,b=b,call=s[len(": verifiedClaim ("):].rsplit(") ",1)[0])
 return E,routes,scores

def observe(calls):
 text=P("Probe.lean").read_text()
 for c in calls:
  k,args,b=plain.parse(": verifiedClaim ("+c+") false")
  assert k in challenges.PAIRS
  text+="#eval observe ("+c+")\n"
 r=subprocess.run(lean+["--stdin"],input=text,text=True,capture_output=True,timeout=35,env=dict(os.environ,LEAN_PATH=str(F.resolve())))
 out=r.stdout.splitlines()
 if r.returncode or r.stderr or len(out)!=len(calls) or not set(out)<={"true","false"}:raise ValueError((r.returncode,r.stderr[:320],list(filter(lambda t:t not in ["true","false"],out))[:8]))
 return [t=="true" for t in out]
if __name__=="__main__":
 E,routes,scores=read();print(len(E),len(routes))
 pairs=list(challenges.predictions());print("controls",len(pairs));assert observe([c for c,b in pairs])==[b for c,b in pairs]
