"""Numeric projection to formal-bulk Replay on exact premises, not independent interpretation."""
from fractions import Fraction
from pathlib import Path
import os,subprocess,sys,collections,json,math
import pyarrow.parquet as pq,pyarrow as pa
pa.set_cpu_count(1);pa.set_io_thread_count(1)

def scaled(xs):
 fs=list(map(Fraction,xs));n=math.lcm(*[x.denominator for x in fs]);return [int(x*n) for x in fs]

def levelbound(p):
 # X ⊆ Y: maximum X/Y=1 (all n vote yes). X ⊋ Y: take X=n and Y at its
 # positive minimum. All layers between the two can equal Y. No weights.
 x,y=(p.get(k,d) for k,d in [('numerator','yes'),('denominator','present')]);n=p['size']
 level={'yes':0,'cast':1,'present':2,'all':3}
 if level[x]<=level[y]:return n,n
 return n,max(1,p.get('quorum',1)) if y=='present' else 1

def projection(op,p):
 if op=='sum':return [6,*scaled([p.get('whole',100),*p['parts']])]
 if op=='quorum':return [7,p['required'],p['size']]
 if op=='bounds':return [7,*scaled([p['lower'],p['upper']])]
 if op in ('vote','over'):
  a,b=levelbound(p)
  if op=='over':return [7,a,b]
  r=Fraction(p.get('ratio','1/2'));strict=p.get('strict',True)
  if r==Fraction(1,2):return [15,a,b,int(strict)]
  return [7,r.numerator*b+int(strict),r.denominator*a]
 if op=='window':
  from datetime import date
  return [7,*[date.fromisoformat(p[k]).toordinal() if isinstance(p[k],str) else p[k] for k in ('start','end')]]
 if op=='bands' and len(p['bands'])==2 and Fraction(p.get('step',1))==1 and p.get('test','either')=='either':
  xs=[*p['bands'][0],*p['bands'][1],p['lo'],p['hi']]
  if None not in xs:
   a,b,c,d,l,h=map(Fraction,xs)
   if (a,d)==(l,h) and a<=b<=d and a<=c<=d and all(x.denominator==1 for x in (a,b,c,d)):return [2,a,b,c,d]
 if op=='guard' and not p.get('unless'):
  a=[Fraction(u) for u,v in p['ranges'] if u is not None];b=[Fraction(v) for u,v in p['ranges'] if v is not None]
  if a and b:return [7,*scaled([max(a),min(b)])]
 if op=='guard' and len(p['ranges'])==len(p.get('unless',[]))==1:
  (a,b),=p['ranges'];(c,d),=p['unless']
  if not None in (a,b,c,d):return [9,*scaled([a,b,c,d])]
  if b==d==None and a!=None and c!=None:
   x,y=scaled([a,c]);return [7,x+1,y]
 if op=='meaning' and len(p['need'])==1:return [3,1,*[int(x==p['need'][0]) for x in p['provides']]]
 if op=='moved':
  a=p['cited'];b=p['actual']
  if type(a)==type(b)==int:return [8,a,b]
  ids={x:i for i,x in enumerate(dict.fromkeys([a,b]))};return [8,ids[a],ids[b]]
 if op=='clash' and p['left']==p['right'] and {p['a'],p['b']} <= {'must','must_not'}:return [14,int(p['a']=='must'),int(p['b']=='must')]

def emit(q):
 if q['status'] not in ('clear','candidate'):return
 for tag,change in [('base',{}),('control',q['answer'].get('control'))]:
  if change is None:continue
  if q['op'] in ('cycle','order'):
   if tag=='control':
    a,b=change['edges'][0];m=[a,b,a]
   elif q['status']=='candidate':m=q['answer']['case']['chain']
   else:continue
   es=set(map(tuple,change.get("edges",q["args"]["edges"])));assert len(m)>1 and m[-1]==m[0] and all((a,b) in es for a,b in zip(m,m[1:]))
   ids={x:j for j,x in enumerate(dict.fromkeys(m))};j=[ids[x] for x in m];n=len(m)-1
   if not 0<n<=512:continue
   v=[12,1,j[0],j[1],n,*[v for a,b in zip(j,j[1:]) for v in (a,b)],*range(1,n)]
   yield tag,' '.join(map(str,v)),True
   continue
  v=projection(q['op'],{**q['args'],**change})
  if not v:continue
  try:
   w=[int(x) for x in v]
   if not all(Fraction(x)==y for x,y in zip(v,w)):continue
  except (TypeError,ValueError):continue
  yield tag,' '.join(map(str,w)),tag=='control' or q['status']=='candidate'

def replay(root):
 cache=collections.defaultdict(list);stats=collections.Counter()
 for p in Path(root).glob('*/rules.parquet'):
  if not (p.parent/'done.json').exists() or p.parent.name.endswith('.pending'):continue
  if json.loads((p.parent/"done.json").read_text()).get("release")!="p2":continue
  for b in pq.ParquetFile(p).iter_batches(use_threads=False):
   for r in b.to_pylist():
    if r['kind'] in ('rule','join'):continue
    stats['questions']+=1;q=json.loads(r['payload']);read=False
    for tag,line,expected in emit(q):
     cache[line].append((expected,q['op'],tag));stats[tag]+=1;read=True
    if not read:stats['not projected']+=1
 if not cache:print(stats);return
 prog=subprocess.run(['bash','lean.sh'],cwd='../formal-bulk',text=True,input='\n'.join(cache)+'\n',stdout=subprocess.PIPE,timeout=160,check=True)
 results=prog.stdout.splitlines();assert len(results)==len(cache),(len(results),len(cache))
 for line,v in zip(cache,results):
  for expected,op,tag in cache[line]:stats[('ok:' if v==str(int(expected)) else 'mismatch:')+op]+=1
 print(len(cache),'different certificates',stats);assert not any(k.startswith('mismatch:') for k in stats)
if __name__=='__main__':replay(sys.argv[1] if len(sys.argv)>1 else 'run1')
