import json, os
rows=[json.loads(l) for l in open("/data/lint/work/ast/leg/out/census_units.jsonl")]
F=[r for r in rows if r.get("famkey")=="F1A"]
base={"n":"/data/lint/index/","s":"/data/lint/sub/index/","l":"/data/lint/local/index/","2":"/data/lint/nat2/index/"}
out=[]; skip=[]
for r in F:
    u=r["u"]; p,name=u.split(":",1)
    note=""
    if u in ("n:ee",): skip.append((u,"P2 pilot")); continue
    if u in ("n:jp",): skip.append((u,"P5 pilot")); continue
    root=r.get("root") or ""
    if "coe-ecthr" in root or os.path.exists(os.path.join(root,"SEALED.md")): skip.append((u,"sealed")); continue
    if name=="at" or name.startswith("at-") or name.startswith("at_"): skip.append((u,"RIS")); continue
    mp=base[p]+name+"/META.json"
    ad="?"
    try:
        m=json.load(open(mp)); ad=m.get("adapter",{}).get("name","?")
    except Exception as e: ad="no-meta"
    out.append((r["provs"],u,r["acts"],",".join(r.get("langs") or []),r.get("lay"),r.get("hist"),root,ad))
out.sort(key=lambda x:(-x[0],x[1]))
with open("/tmp/grp/repo-prov-units.tsv","w") as f:
    f.write("unit\tacts\tprovisions\tlanguages\tlayout\thistory\troot\tadapter\n")
    for pr,u,a,l,lay,h,root,ad in out: f.write(f"{u}\t{a}\t{pr}\t{l}\t{lay}\t{h}\t{root}\t{ad}\n")
print(len(out), sum(x[0] for x in out), skip)
import collections; print(collections.Counter(x[7] for x in out)); print(collections.Counter(x[4] for x in out))
print(out[:5])
