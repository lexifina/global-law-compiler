"""Fail-closed collection boundary for supplementary workers (only call once)."""
from privacy import *
_raw=core.inventory
_orig_acts=core.acts
_run=core.run
_Fault=core.Fault

def secure(x,c):
 if x['cc'] in BLOCK:raise ValueError('scope')
 d,sel,p=_raw(x,c)
 ok=allowed(p,set(d)) if d else set()
 c['suppressed']=sum(sel[a][1] for a in d if a not in ok)
 return {a:d[a] for a in ok},sel,p
class Minimal(_Fault):
 def write(self,s):
  v=json.loads(s);u={k:v.get(k) for k in ['collection','sha256','reason']}
  for k,r in [('act','act'),('provision','prov')]:u[r+'_sha']=digest(v[k])
  self.f.write(dump(u)+'\n')
def run2(x):
 if x['cc'] in BLOCK:return
 dest=core.out/(x['sig']+'-'+digest(x['path'])[:12]);f=dest/'done.json'
 if f.exists():return
 # Never reuse a partial directory, including an empty collection with stale parquet.
 tmp=dest.with_name(dest.name+'.pending')
 for n in ('rules.parquet','tree_faults.jsonl.gz'):
  p=tmp/n
  if p.exists() and not p.is_symlink():p.unlink()
 _run(x)
 if f.exists():
  v=json.loads(f.read_text());v['release']=REV;t=f.with_name('done.new');t.write_text(dump(v));os.replace(t,f)
def activate():
 core.inventory=secure;core.Fault=Minimal;core.run=run2

def bridge_clean():
 f=Path('bridge/pl')
 if not f.is_file():return
 rows=[];want=set()
 with gzip.open(f,'rt') as fh:
  for line in fh:
   s=json.loads(line)['source'];assert s['collection']=='index/pl';want.add(s['act']);rows.append((s['act'],line))
 ok=allowed(trees1.checkpath(core.base/'index/pl'),want);tmp=f.with_suffix('.new')
 with gzip.open(tmp,'wt') as out:
  for a,line in rows:
   if a in ok:out.write(line)
 os.replace(tmp,f);print('PL retained',len(ok),len(want),flush=True)

def control():
 import anchors
 for p in Path('anchors').glob('*/*'):
  if p.name in ['anchors.parquet','tree_faults.jsonl.gz'] and p.is_file():p.unlink()
 activate();anchors.inventory=secure;anchors.Fault=Minimal
 anchors.work()
if __name__=='__main__':bridge_clean();control()
