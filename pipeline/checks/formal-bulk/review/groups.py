import json,sys,hashlib
from collections import Counter
from pathlib import Path
r=Path("review");p=r/"samples.json";q=r/"semantic.json";D=json.load(p.open());s=json.load(q.open());assert hashlib.sha256(p.read_bytes()).hexdigest()==s["sha256"]
if len(sys.argv)==1:
 print(" ".join(g for g,z in D.items() if len(z)==60 and g not in s["by_group"]))
for g in sys.argv[1:]:
 if g.startswith("+"):
  k,*ii=g[1:].split(":");assert len(D[k])==60 and k not in s["by_group"];s["by_group"][k]={"reject":[int(j) for j in ii]};continue
 print(g,len(D[g]),"|".join(x[2] for x in D[g]))
if sys.argv[1:]:
 t=q.with_suffix(".new");t.write_text(json.dumps(s));t.replace(q)
