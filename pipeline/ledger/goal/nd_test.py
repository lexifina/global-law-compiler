from nd_pairs import cases
from pathlib import Path
import hashlib,os,sys,json,collections
sha=lambda b:hashlib.sha256(b).hexdigest()
A=list(cases());inp=sha(json.dumps(A,sort_keys=True).encode());assert len({d['s'] for d in A})==len(A)==168
m=json.load(open('nd_meta.json'));os.chdir('release');sys.path.insert(0,os.getcwd());import rules_wide as r
from pyarrow import array
for p,h in m['sha'].items():
 if p in ['audit.py','registry.json'] or '/' in p and not p.startswith('deps/'):continue
 assert sha(Path(p).read_bytes())==h
assert len(r.num)==78
n=collections.defaultdict(collections.Counter);dit={}; masks=r.masks(array([a['s'] for a in A]))
assert len(masks)==len(A)
for a,v in zip(A,masks):
 s=a['s'];l=a['l'];cls=a['cls'];assert l in r.num and v==r.mask(s)
 check=lambda x:x['k']=='num' and x['rule']=='values disagree'
 h=[x for x in r.run(s,l,v=v) if check(x)]
 raw=[x for x in r.run(s,l,v=4) if check(x)]
 def counted(x):return cls!='fault' or (a['a'],a['b'],a['pair'])==(x['a'],x['b'],x['anchor'])
 g=[x for x in h if counted(x)];b=[x for x in raw if counted(x)]
 z=dict(n=1,gate=int(bool(v&4)),alarm=int(bool(h)),counted=int(bool(g)),priority=int(any(x['score']>=8 for x in g)),without_gate=int(bool(b)))
 for t in ['all',l,a['k']]+(['plain'] if a['k'] in ['left','right','colon'] else []):n[t+':'+cls].update(z)
 dit[a['id']+':'+cls]=z
assert len(dit)==168
print(json.dumps(dict(test='nd-06 exact alarm, values, span; twins & others any alarm',inputs_sha=inp,scores=n,by_id=dit),indent=1))
