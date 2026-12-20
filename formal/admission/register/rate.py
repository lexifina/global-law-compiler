"""Read locked questions; benchmark computation only, excluding receipt loading and text processing."""
from formal.solver import compile_rules,z
from formal.replay import replay
import gzip,json,hashlib,collections,statistics,time
from pathlib import Path as P
base=P('proofs/register');tally=collections.defaultdict(list)
assert z.get_version_string()=='4.15.4'
for b,(ps,r) in zip(map(json.loads,gzip.open(base/'boxes.gz')),map(json.loads,gzip.open(base/'records.gz')),strict=True):
 assert b['receipt']==r['receipt'];q=r['question'];tally[b['template']+(':points'if b['trivial'] else '')].append((b,q))
def calculated(q):
 t=q['template'];r=q['rules'];l,h=q['domain']
 if t=='impossible':
  a,b=r['rows'];return not (a[0]==b[0] and l<=a[0]<=h)
 a,b=r['a'][0][0],r['b'][0][0];op=r['mode']
 if op=='both':return a==b and l<=a<=h
 if a==b:return False
 if op=='a_only':return l<=a<=h
 if op=='b_only':return l<=b<=h
 assert op=='either';return l<=a<=h or l<=b<=h
def replayed(q):
 t=q['template'];ranges,_=replay(t,q['rules'],q['domain']);assert not ranges.get('unknown');return not ranges['eligible'] if t=='impossible' else bool(ranges['hit'])
def solver(q):
 t=q['template'];x=z.Int('case');l,h=q['domain'];s=z.Solver();s.set(timeout=2000)
 s.add(x>=l,x<=h,compile_rules(t,q['rules'],x)['eligible' if t=='impossible' else 'hit']);v=s.check();return None if v==z.unknown else (v==z.unsat if t=='impossible' else v==z.sat)
def trial(fn,rs,k):
 c=time.process_time();w=time.monotonic();tot=len(rs)*k
 for _ in range(k):out=[fn(q)for b,q in rs]
 cpu=(time.process_time()-c)*1e6/tot;wall=(time.monotonic()-w)*1e6/tot
 return dict(records=len(rs),iterations=k,cpu_s_million=round(cpu,4),elapsed_s_million=round(wall,4),different=sum(o is not None and o!=b['global_hit'] for o,(b,q) in zip(out,rs)),unknowns=out.count(None))
results={}
for t,rs in sorted(tally.items()):
 sample=sorted(rs,key=lambda p:p[0]['receipt'])[:64];full=sum(b['full_ms'] for b,_ in rs)*1000/len(rs)
 r=results[t]=dict(receipts=len(rs),distinct=len(set(b['hash'] for b,_ in rs)),submitted_hits=sum(b['global_hit'] for b,_ in rs),full_wall_s_million_recorded=round(full,2),calls=sum(b['calls'] for b,_ in rs),replay=trial(replayed,rs,max(1,1000//len(rs))),query=trial(solver,sample,1),like_for_like=trial(replayed,sample,50))
 if t.endswith(':points'):r.update(direct=trial(calculated,rs,100),paired_direct=trial(calculated,sample,500))
 print(t,len(rs),r['replay']['cpu_s_million'],r['query']['cpu_s_million'],flush=True)
files=[base/k for k in ('records.gz','boxes.gz')]+[P('kit/formal')/k for k in ('solver.py','replay.py')]
(base/'rate.json').write_text(json.dumps(dict(origins={str(f):hashlib.sha256(f.read_bytes()).hexdigest()for f in files},results=results),indent=2))
