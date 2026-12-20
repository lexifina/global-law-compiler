"""Aggregate complete and index-only shards; one record per matched tree node; ambiguous joins never promoted."""
from lift import *
from collections import defaultdict
test();wait();start=time.process_time();tasks=discover();folder=Path('lift');version=sha(b''.join(Path(z).read_bytes() for z in ['lift.py','pack.py','sort.json','lift/plan.json']));CODES=defaultdict(C);cpu=C();exceptions=[];pins=hashlib.sha256();ff=set();pf=set();fk=set();pk=set();both=set();quality=C();cross=C()
for idx,(code,p,seal) in enumerate(tasks):
 if idx%10==0:wait()
 fp=folder/('%05d.json'%idx);A=CODES[code];A['planned']+=1
 if not fp.exists():
  t=Path(p)/'tables';kind='index_only' if {z.name for z in t.iterdir()}=={'index_act.jsonl'} else 'incomplete';A[kind]+=1;exceptions.append([idx,kind]);continue
 j=json.loads(fp.read_bytes());assert (j['idx'],j['code'],j['version'],j['seal'])==(idx,code,version,seal);assert sha(fp.with_suffix('.gz').read_bytes())==j['sha'];pins.update(fp.read_bytes());A.update(j['counts']);A['finished']+=1;cpu[code]+=j['cpu'];n=C()
 with gzip.open(fp.with_suffix('.gz')) as f:
  for l in f:
   u,d,a,b,pair,k,q,s=json.loads(l);u=bytes.fromhex(u);assert len(u)==16 and 0<=a<b and k in ('exact','trim');n['identified' if pair else 'pending']+=1;quality[code+'|'+str(q)+'|'+str(s)]+=1
   if u in ff:cross['repeat_fp']+=1
   ff.add(u)
   if pair:
    z=h(json.dumps(pair).encode());v=u+z
    if v in both:cross['same_link']+=1
    else:
     if z in pk:cross['pair_many_fp_extra']+=1
     if u in pf:cross['fp_many_pair_extra']+=1
    pk.add(z);pf.add(u);both.add(v)
 for k in ('identified','pending'):assert n[k]==j['counts'].get(k,0)
print('shards:',sum(x['finished'] for x in CODES.values()),'of',len(tasks),len(exceptions),flush=True)
out=dict(version=version,checks=sha(Path(__file__).read_bytes()),seal=pins.hexdigest(),by_family=CODES,exceptions=exceptions,distinct=dict(fp=len(ff),fp_with_pair=len(pf),pairs=len(pk),links=len(both)),repeats=cross,quality=quality,cpu_seconds_by_family=cpu,count_cpu=time.process_time()-start,scope='Exact SHA256 blob, one segment and same unit/file, unique BLAKE2b-128 match on all or trimmed bytes. Diagnostic only. No occurrence citations or implied in-force determination.')
print(out['distinct'],cross,round(sum(cpu.values()),2));Path('joined.new').write_text(json.dumps(out,indent=1));Path('joined.new').replace('joined.json')
