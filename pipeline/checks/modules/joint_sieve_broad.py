"""Sieve already checked joint exports (broad). Plan/verify order by hash of raw records.
Excludes drifted units even in raw shard copies. All retained and withheld rows
are in original order; offsets and counters preserved. Atomic by file, once only.
"""
from pathlib import Path
import collections,os,sys,json,hashlib,gzip,time
import joint_guard as guard
D=Path(__file__).resolve().parent/'joint';C=collections.Counter
stats=json.load(open(D/'broad.stats.json'));bad=json.load(open(D/'broad.errors.json'));qa=json.load(open(D/'broadcheck.json'))
assert not stats['missing'] and not qa['missing'] and qa['rows_checked'] and qa['received']==stats['planned']
assert len(bad)==stats['errors']==stats['changed']==qa['changed_units']==stats['planned']-stats['units']
key=lambda x:(x['part'],x['unit']);assert all(x['sig']!=x['old'] and not x['fault'] for x in bad)
quarantine={key(x) for x in bad};expect=C()
for x in bad:expect.update(x['hits'])
contracts=json.load(open(D/'broadout/contract.json'));report=dict(tag='broad',live=True,files={});assert qa['contract_sha']==hashlib.sha256((D/'broadout/contract.json').read_bytes()).hexdigest()
family=['text','logic','refs','cross'];j={};m={};ids={};tot=C();sk=C();r=C();stamp=time.monotonic();plans={};out={}
for g in family:
 ids[g]=0;j[g]=hashlib.sha256();m[g]=hashlib.sha256();plans[g]={}
for f in sorted((D/'broadout').glob('s*.gz')):
 u=hashlib.sha256();v=hashlib.sha256();n=C();skip=C();why=C();drift=C();tmp=f.with_suffix('.gz.sieved')
 with gzip.open(f,'rb') as a,gzip.open(tmp,'wb',compresslevel=2) as b:
  for line in a:
   u.update(line);x=json.loads(line);k=x['k'];assert not x.get('hold')
   if key(x) in quarantine:reason='changed';drift[k]+=1;expect[k]-=1;g=None
   else:
    n[k]+=1;g=stats['checks'][k]['family'];j[g].update(line);reason=guard.reject(x)
    if reason:skip[k]+=1;why[reason]+=1
   if reason:
    global_index=ids[g] if g else 0
    if g:plans[g][global_index]=reason
    for attr in ['title','words','url','prov','act','why','sha','evidence']:x[attr]=''
    x.update(hold=reason,position=0,sha='0'*24,words='·'*min(400,x['b']-x['a']));x['evidence']=x['words']
    line=(json.dumps(x,ensure_ascii=False)+'\n').encode()
   if g:m[g].update(line);ids[g]+=1
   b.write(line);v.update(line)
 info=dict(raw=u.hexdigest(),post=v.hexdigest(),hits=n,excluded=skip,byreason=why,drift=drift);report['files'][str(f.relative_to(D))]=info;tot.update(n);sk.update(skip);r.update(why)
 print(f.name,sum(n.values()),sum(skip.values()),round(time.monotonic()-stamp,1),flush=True)
assert not any(expect.values())
assert tot==C({k:d['flags'] for k,d in stats['checks'].items()})
for g in family:
 f=D/(g+'.broad.jsonl.gz');tmp=f.with_suffix('.gz.sieved');u=hashlib.sha256();v=hashlib.sha256();n=C();skip=C();why=C();i=0
 with gzip.open(f,'rb') as a,gzip.open(tmp,'wb',compresslevel=2) as b:
  for line in a:
   u.update(line);x=json.loads(line);k=x['k'];n[k]+=1
   if reason:=plans[g].get(i):
    skip[k]+=1;why[reason]+=1
    for attr in ['title','words','url','prov','act','why','sha','evidence']:x[attr]=''
    x.update(hold=reason,position=0,sha='0'*24,words='·'*min(400,x['b']-x['a']));x['evidence']=x['words']
    line=(json.dumps(x,ensure_ascii=False)+'\n').encode()
   v.update(line);b.write(line);i+=1
 assert i==ids[g] and u.digest()==j[g].digest() and v.digest()==m[g].digest()
 report['files'][str(f.relative_to(D))]=dict(raw=u.hexdigest(),post=v.hexdigest(),hits=n,excluded=skip,byreason=why)
 print(g,sum(n.values()),sum(skip.values()),round(time.monotonic()-stamp,1),flush=True)
report.update(hits=tot,excluded=sk,reasons=r);plan=D/'broad.sieve-plan.json';plan.write_text(json.dumps(report,indent=1,sort_keys=True))
for f in report['files']:
 p=D/f;os.replace(p.with_suffix('.gz.sieved'),p)
os.replace(plan,D/'broad.sieve.json');print('done',sum(tot.values()),sum(sk.values()),r,flush=True)
