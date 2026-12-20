"""Second computational path, same author and data.
No generator imports. Independent of cached outputs for abstract agreement patterns.
"""
from itertools import product,combinations
from pathlib import Path
import copy,gzip,json,sys
assert __debug__
def row(x,y,w,z,c,d):
 # Signal XOR from change of partition into equal inputs; no detector code used.
 return ''.join('1' if len({a,b})!=len({x,y}) else '0' for a,b in [(w,y),(x,z),(w,z),(c,y),(x,d),(c,d),(x,y)])

def measure(k,x,y):
 high=(1<<k)-1
 return row(x,y,x&high,y&high,high if x>high else x,high if y>high else y)

def abstract():
 # Only order and equality of x,y,rx,ry,m-1 matter: t<m is t<=m-1.
 # Rank-compress onto 5 representatives incl. predecessor, reconstruct m.
 masks=set();outside={}
 for x,y,r,s,u in product(range(5),repeat=5):
  guards=[x>u or r==x,y>u or s==y,r<=u,s<=u,x!=y or r==s]
  v=row(x,y,r,s,min(x,u),min(y,u))
  if all(guards):masks.add(v)
  if guards.count(False)==1:outside.setdefault(guards.index(False),{})[v]=(x,y,r,s,u+1)
 for j in range(5):assert outside[j].keys()-masks
 assert len(masks)==10
 # Every vector is actually attainable for each requested width (also check 1 bit).
 for k in (1,8,16,32,64):
  m=1<<k;pts=[0,m-1,m,m+1,2*m-1,2*m]
  assert {measure(k,x,y) for x,y in product(pts,repeat=2)}==masks
 return masks

def gaps(rows):return {(i,j) for i,j in combinations(range(7),2) if all(r[i]==r[j] for r in rows)}
def validate(z,k,observations,masks):
 prior=set(observations);assert prior==set(z['prior'])
 # Try every set of three, including prior rows. Duplicates or fewer cannot refine further.
 assert all(gaps(prior|set(c))for c in combinations(masks,3))
 good=[c for c in combinations(masks-prior,4)if not gaps(prior|set(c))]
 assert len(good)==z['ways'] and z['min_rows']==len(z['added'])==4
 rows=[]
 for trial in z['added']:
  x,y=trial['inputs'];obs=measure(k,x,y);assert trial['flag']==bool(abs(x-y)) and obs==trial['mask'];rows.append(obs)
 assert not gaps(prior|set(rows)) and len(set(rows))==4
 assert all(gaps(prior|set(rows)-{r}) for r in rows)

def judge(q,a,m,e):
 assert q['id']==a['id']==m['original_id']==e['id'] and m['action']=='retire' and m['new_id'] is None
 assert q==m['before']==m['after'] and not q['excellent'] and q['failed'] and q['q']==0
 x,y,op=json.loads(a['statement']);assert op=='same' and e['background']==[x,y]
 assert e['flag']==bool(abs(x-y)) and q['query']==['sat' if x==y else 'unsat']
 for j,r in enumerate(e['drops']):
  u,v=r['witness'];eq=[u-x,v-y,u-v];assert sum(map(abs,eq))==abs(eq[j]) and r['answer_changed']==bool(eq[j])
 for k in ('left','right','both'):
  for sign,(u,v) in enumerate(e['free'][k]):
   assert min(u,v)>=0 and bool(u-v)==sign and (k!='left'or v==y)and(k!='right'or u==x)
 assert len(e['twins'])==4
 for t in e['twins']:
  u,v=t['inputs'];assert bool(u-v)==t['observed']==t['predict']!=t['swapped'] and t['swap_rejected']
  assert v==y if t['side']==0 else u==x
 for k,obs in e['masks'].items():assert obs==measure(int(k),x,y)

def main():
 p=Path('manifest.jsonl'+('.stage' if sys.argv[1:] == ['stage'] else ''))
 es=list(map(json.loads,open('evidence.jsonl')));masks=abstract();n=0
 for (q,a),m,e in zip(map(json.loads,gzip.open('sources.jsonl.gz')),map(json.loads,p.read_bytes().splitlines()),es,strict=True):
  judge(q,a,m,e)
  for j in range(6):
   t=copy.deepcopy(m);u=copy.deepcopy(e)
   if j==0:t['after']['failed']=[]
   if j==1:t['new_id']='not-null'
   if j==2:t['after']['points']['binding']=25
   if j==3:u['twins'][0]['observed']=True
   if j==4:u['drops'][0]['witness'][1]+=1
   if j==5:u['masks']['8']='1111111'
   try:judge(q,a,t,u)
   except AssertionError:n+=1
   else:raise ValueError((q['id'],j))
 panels=json.load(open('panels.json'))['panels'];count=0
 for name in ('dev','test','all'):
  for k in (8,16,32,64):
   obs=[e['masks'][str(k)] for e in es if name=='all' or name in e['id']]
   validate(panels[name][str(k)],k,obs,masks);count+=1
 assert n==756
 print('replay',len(es),'rejected',n,'rank vectors',len(masks),'minimal panels',count)
main()
