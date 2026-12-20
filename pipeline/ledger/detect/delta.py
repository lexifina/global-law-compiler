"""Paired incremental replay; production detector, signatures forced to miss. Read labelled sample in memory only."""
from cases import *
from types import SimpleNamespace
import runpy,gzip,tempfile,pyarrow as pa
sample='bench/test.jsonl'

def load():
 index={q['key']:q for q in lines(sample)};groups=C.defaultdict(list);stats=C.Counter();skipped=0
 for x,t in cases('test'):
  y=index[x['key']];assert y['passage']==x['passage'] and y['status']==x['status']
  if not t or not x['level'] in levels or x['kind'] in ['Outdated name','Past expiry']:
   skipped+=1;continue
  if y['score']>0:stats[y['status']]+=1
  groups[x['cc']].append((x,t))
 return groups,stats,skipped

def paired(bin,groups,repeat):
 d=runpy.run_path(bin)['detect'];module=d.__globals__
 def source(p,act,x):
  for row,text in groups[x['cc']]:
   k=row['key'];act[k]=(row['level'],module['language'](row['lang']),'ok','')
   for _ in range(repeat):yield [k],[k],pa.array([text],type=pa.string())
 module['tree']=source
 with tempfile.TemporaryDirectory(dir='bench') as td:
  def once(name,prev=None):
   a=SimpleNamespace(tree='test.input',out=td+'/'+name,previous=td+'/'+prev if prev else None,recheck=True)
   module['args']=a;start=time.monotonic();tm=time.process_time();wall=cpu=hits=n=reused=0;digest=hashlib.sha256()
   for c in sorted(groups):
    x=dict(part='trial',unit=c,cc=c,levels=levels,path=a.tree);z=d(x)
    root=Path(a.out)/'trial'/c;q=json.load(open(root/'done.json'));wall+=q['seconds'];cpu+=q['cpu'];n+=q['n'];reused+=q['reused'];hits+=z[3]
    digest.update((root/'hash').read_bytes());digest.update(gzip.open(root/'hits.gz').read())
   return dict(cpu=round(cpu,5),seconds=round(wall,5),elapsed=time.monotonic()-start,raw=hits,rows=n,reused=reused,sha=digest.hexdigest())
  # Warm imports / dictionaries and seed the old unchanged rows; recompute baseline from scratch.
  warm=once('seed');a=once('full');b=once('reuse','seed');assert warm['sha']==a['sha'];return a,b,module['version']
if __name__=='__main__':
 fixture={'us':[({'key':'one','lang':'en','level':'acts'},'It is for the the period of ten days.')]}
 for exe in ['detect','detect-next']:
  a,b,v=paired(exe,fixture,2);print('duplicate',exe,a['raw'],b['raw'],a['sha']==b['sha'],flush=True)
  assert a['raw']>0 and (a['sha']==b['sha'])==(exe=='detect-next')
 g,lab,skip=load();aa,bb,old=paired('detect',g,1);assert aa['sha']==bb['sha'];a,b,v=paired('detect-next',g,1)
 assert a['sha']==aa['sha']==b['sha'] and b['reused']==a['rows']
 rec=dict(at=now(),before=a,after=b,prior=aa,previous=old,release=v,skipped=skip,alarms_on_labelled_spans=lab,source=hashlib.sha256(Path(sample).read_bytes()).hexdigest(),note='Test passages in memory, cases and detector versions fixed. The manifest was forced to miss; all eligible texts were unchanged. The same raw rows, offsets and evidence, byte for byte. Confirmed and rejected counts refer to aligned alarms from the original span replay, not any other alarms in the passage. No reader calls in either run; infrastructure price unknown. Timings exclude environment startup.')
 print(rec);put('bench/delta.json',rec)
