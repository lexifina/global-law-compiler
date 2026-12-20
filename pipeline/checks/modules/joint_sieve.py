"""Quarantine likely out-of-scope rows without losing counters/order or span audit.
Run from detect via ./run modules/joint_sieve.py {pilot,broad} [--apply]. Post-QA only.
Never writes to any peer directory. Shard line and family line independently tested.
"""
import gzip,json,hashlib,collections,sys,os
from pathlib import Path
import joint_guard as guard
C=collections.Counter
D=Path(__file__).resolve().parent/'joint';tag=sys.argv[1];assert tag in ('pilot','broad');live='--apply' in sys.argv
stats=json.load(open(D/f'{tag}.stats.json'))
assert not any(stats[k] for k in ['changed','diff','errors','missing'])
def stream(f):
 n=C();sk=C();u=hashlib.sha256();v=hashlib.sha256();out=f.with_suffix('.sieved');byreason=C()
 with gzip.open(f,'rb') as a, gzip.open(out if live else os.devnull,'wb',compresslevel=2) as b:
  for line in a:
   u.update(line);x=json.loads(line);k=x['k'];n[k]+=1
   if x.get('hold'):reason=x['hold']
   else:reason=guard.reject(x)
   if reason:
    sk[k]+=1;byreason[reason]+=1
    for field in ['title','words','url','prov','act','why','sha','evidence']:x[field]=''
    x['hold']=reason;x['words']='·'*min(400,x['b']-x['a']);x['evidence']=x['words'];x['position']=0;x['sha']='0'*24
    line=(json.dumps(x,ensure_ascii=False)+'\n').encode()
   v.update(line);b.write(line)
 if live:
  if sk:os.replace(out,f)
  else:out.unlink()
 return dict(raw=u.hexdigest(),post=v.hexdigest(),hits=n,excluded=sk,byreason=byreason)
sets=([D/f'{k}.{tag}.jsonl.gz' for k in ['logic','refs','text','cross']],sorted((D/(tag+'out')).glob('s*.gz')))
report=dict(live=live,tag=tag,files={});nums=[]
for files in sets:
 total=C();skip=C();r=C()
 for f in files:
  meta=stream(f);report['files'][str(f.relative_to(D))]=meta
  total.update(meta['hits']);skip.update(meta['excluded']);r.update(meta['byreason'])
 assert total==C({k:v['flags'] for k,v in stats['checks'].items()})
 print('total',sum(total.values()),'excluded',sum(skip.values()),'causes',dict(r),flush=True);nums.append((total,skip,r))
assert nums[0]==nums[1]
report.update(hits=total,excluded=skip,reasons=r)
(D/(tag+('.sieve.json' if live else '.sieve-plan.json'))).write_text(json.dumps(report,indent=1,sort_keys=True))
