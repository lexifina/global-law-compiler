"""Match accepted local store to policy-filtered statute inventories. One process."""
import os,sys,types,ast,pathlib,re,pyarrow as pa,pyarrow.parquet as pq,pyarrow.compute as pc
# Import just shared accessors; plan root here differs from compute host.
m=types.ModuleType('trees');m.__dict__.update(dict(re=re,pa=pa,pc=pc,pq=pq,PATH=pathlib.Path,tax=re.compile(pathlib.Path('../formal-bulk/tax.re').read_text().strip())))
t=ast.parse(pathlib.Path('../compose/trees.py').read_text());t.body=[n for n in t.body if (isinstance(n,ast.Assign) and getattr(n.targets[0],'id','') in ('identity','private','exclude')) or (isinstance(n,ast.FunctionDef) and n.name=='get')];exec(compile(t,'trees.py','exec'),m.__dict__);sys.modules['trees']=m
import run1
from run1 import *
from pilots import trim
run1.base=Path('/data/lint');pa.set_cpu_count(1);pa.set_io_thread_count(1)
run1.ready=lambda:None

def build(cc,sub,pin):
 store=Path('/data/lint/ast-store')/sub;path='index/'+cc;c=collections.Counter();p=run1.base/path
 x=dict(sig=sig(p),cc=cc,path=path);d,sel,p=inventory(x,c);valid=collections.defaultdict(set)
 for a,rows in acts(x,d,sel,p,c):
  for key,l,text in rows:
   if text and eligible(text):valid[a].add(digest(text))
 print(cc,len(valid),c,flush=True)
 dest=Path('bridge');dest.mkdir(exist_ok=True)
 def approve(n):
  ext=n.get('ext') or {};a=ext.get('act') if cc=='pl' else works.get(n['tree_id'])
  if a in valid:return dict(act=a,compiler=pin,collection=path)
 def fault(s,e):c['tree_rejected']+=1
 temp=dest/(cc+'.new')
 with gzip.open(temp,'wt') as f:
  for dr in sorted(store.glob('s[0-9]*')):
   mf=json.loads((dr/'manifest.json').read_text());require(mf['commit'].startswith(pin),'pin')
   works={} if cc=='pl' else {r['tree_id']:r['work'].removeprefix('w:gb/') for r in trees1.rows(dr,'tree') if r.get('work')}
   for r in trees1.shard(dr,approve,fault):
    if trim(r) and r['source']['sha256'] in valid[r['source']['act']]:f.write(dump(r)+'\n');c['linked']+=1
   c['shards']+=1
   if c['shards']%10==0:print(cc,c['shards'],c['linked'],flush=True)
 os.replace(temp,dest/cc);print(cc,c,flush=True)
if __name__=='__main__':
 for cc,sub,pin in [('pl','glc-p4-pl/gen2','e16c3dec'),('gb','glc-p1-uk/gen7','1722a3a7')]:
  if cc in sys.argv[1:]:build(cc,sub,pin)
