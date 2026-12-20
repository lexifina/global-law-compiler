# Measure on actual held formula trees, not labels or copies of study hit rates
from double import metrics,orig,D,z,time,rows,gzip,json,C,P
from lift import compile_rules,x
import statistics as st,hashlib,re
seen={};runs=[];start=time.process_time()
def check(i,p,f,e):
 tag=hashlib.sha256(f.sexpr().encode()).hexdigest();dup=tag in seen
 if not dup:
  m=metrics(f);s=orig();s.set(timeout=100);s.add(f);a=time.process_time_ns();w=time.perf_counter_ns();r=str(s.check());w=(time.perf_counter_ns()-w)/1e6;a=(time.process_time_ns()-a)/1e6
  seen[tag]=dict(m,attempt=r,wall_ms=w,cpu_ms=a)
 rec=seen[tag];assert rec['attempt']in (e,'unknown');runs.append(dict(id=i,sub=p,dup=dup,sha=tag,**rec))
for (paths,v),a in zip(map(json.loads,gzip.open(D/'records.gz')),map(json.loads,gzip.open(D/'boxes.gz')),strict=True):
 q=v['question'];t=q['template'];l,h=q['domain'];g=compile_rules(t,q['rules'],x)['eligible' if t=='impossible'else 'hit'];check('kit:'+a['receipt'],0,z.And(x>=l,x<=h,g),a['both'])
import double
double.replay_inputs(lambda key,f,result,sub=0:check(key,sub,f,result))
with gzip.open(D/'routing.gz','wt') as out:
 for d in runs:print(json.dumps(d),file=out)
print(len(runs),len(seen),C(d['attempt']for d in runs),time.process_time()-start)
for name,t in [('orders',43),('chars',8579),('products',8)]:
 print(name,max(d[name] for d in runs),sum(d[name]>=t for d in runs))
print('wall p50,max',st.median(d['wall_ms']for d in seen.values()),max(d['wall_ms']for d in seen.values()),'cpu sum',sum(d['cpu_ms']for d in seen.values()))
