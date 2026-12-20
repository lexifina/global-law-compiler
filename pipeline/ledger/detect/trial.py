"""One prespecified paired comparison on all three materials. Never accesses the seal."""
from common import *
import replay as lab,rules as old,rules_wide as wide,fresh,runpy
from cases import cases
def rows(path):return list(lines('bench/'+path+'.jsonl'))
def sha(p):return hashlib.sha256(Path('bench/'+p).read_bytes()).hexdigest()
def label(material,rule):
 lab.r=rule;out=C.Counter();by=C.defaultdict(C.Counter)
 for (x,t),y in material:
  assert x['key']==y['key'] and x['passage']==y['passage']
  k=x['status'];g=lab.evaluate(x,t)['score'];out[k]+=int(g>0);by[x['kind']][k]+=int(g>0);out[k+'_n']+=1;by[x['kind']][k+'_n']+=1
  if rule==old:assert g==y['score']
  if g<y['score']:out['lost']+=1
 return out,by
def score(data,rule):
 out={};raw=[]
 for part,rows in data.items():
  stats=C.Counter();n=C.Counter();hits=C.Counter();flags=C.Counter();types=C.Counter();langs=set();start=time.process_time();begin=time.monotonic()
  for x,t,c in rows:
   l=x.get('lang',x.get('l'));l=(l or 'und').lower().split(',')[0].split('-')[0].split('_')[0].strip() or 'und';langs.add(l)
   result=rule.run(t,l,x.get('cc',x.get('c','us')));m=rule.mask(t)
   raw.append((m,C.Counter(uid(i) for i in result)));types.update(i['k'] for i in result);stats['passages']+=1;stats['any']+=int(bool(result));stats['alarms']+=len(result)
   if not c:continue
   k=x['k'];n[k]+=c=='fault';on=k in [v['k'] for v in result]
   if on:(hits if c=='fault' else flags)[k]+=1
  stats.update(cpu=time.process_time()-start,seconds=time.monotonic()-begin)
  out[part]=dict(stats=stats,types=types,languages=len(langs))
  if part=='pairs':out[part].update(caught=sum(hits.values()),clean=sum(flags.values()),pairs=sum(n.values()),targets={k:[hits[k],flags[k],n[k]] for k in n})
 return out,raw

def main():
 spec=json.load(open('bench/gate-plan.json'));assert sha('twins.jsonl')==spec['twins'];assert not Path('bench/preselector.json').exists()
 d=list(zip(cases('test'),rows('test'),strict=True));a=[(x,t,None) for (x,t),y in d if t];f=[(x,t,None) for x,t in fresh.replay()];p=[(x,x[k],k) for x in rows('twins') for k in ('fault','clean')]
 data=dict(pairs=p,known=a,fresh=f);seed=[]
 for r in (old,wide):seed.append(score(data,r)[1])
 before,rs=score(data,old);after,rt=score(data,wide);assert [rs,rt]==seed
 drop=sum(bool((m&~n) or (u-v)) for (m,u),(n,v) in zip(rs,rt,strict=True));print('drop',drop,flush=True)
 for rec,r,bin in [(before,old,'detect-next'),(after,wide,'detect-wide')]:
  rec['version']=runpy.run_path(bin)['version'];rec['aligned'],rec['by_type']=label(d,r);print(rec['version'],rec['pairs'],rec['aligned'],rec['fresh'],flush=True)
 keep=not drop and after['pairs']['caught']>before['pairs']['caught'] and after['pairs']['clean']<=before['pairs']['clean'] and not after['aligned']['lost'] and after['aligned']['rejected']<=before['aligned']['rejected']
 result=dict(before=before,after=after,at=now(),spec=spec,hashes={k:sha(k) for k in ['gate-plan.json','fresh.json','test.jsonl','twins.jsonl']},kept=keep,passages_losing_alarms_or_bits=drop,note='Next release only. Twin targets: positive, clean false alarm, pairs. Warm process seconds include result hashing and one extra mask call; not full-pass estimates. No payment for reading. New alarms on recent law are not confirmations.')
 put('bench/preselector.json',result);print('kept',keep)
if __name__=='__main__':main()
