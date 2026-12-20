"""Two withheld-label software reviewers. Tuple order is not priority; ID is."""
from collections import Counter
from hashlib import sha256
import json

def priority(table,points):
 # Index first, short-circuit after first match.
 rejected=[]
 for p in sorted(points):
  winner=next((i for i,l,h in sorted(table) if l<=p<=h),None)
  if ([] if winner==None else [winner])!=points[p]:rejected.append(p)
 return rejected

def sweep(table,points):
 # Event sweep. Remove at h+1 before recording a point.
 events=[(a,1,i)for i,a,b in table]+[(b+1,0,i)for i,a,b in table]+[(x,2,-1)for x in points]
 active=set();result=[]
 for x,tag,i in sorted(events):
  if tag==0:active.remove(i)
  if tag==1:active.add(i)
  if tag==2 and sorted(active)!=points[x]:result.append(x)
 return result

def run(bands,points):
 trials=[];assert len(bands)==13
 clean=[(i,a,b)for i,(a,b)in enumerate(bands)]
 for i,a,b in clean:
  assert a+1<b and points[a]==points[b]==[i]
  for side,x in [(1,a),(2,b)]:
   direction=1 if side==1 else -1
   for move in [0,direction,-direction]:
    if x+move<bands[0][0] or x+move>bands[-1][-1]:continue
    case=clean.copy();row=list(case[i]);row[side]+=move;case[i]=tuple(row)
    count=2*i+side-1;case=(case+case)[count%13:count%13+13]
    if count>=13:case.reverse()
    typ='stable' if not move else 'shrink' if move==direction else 'expand'
    trials.append((case,dict(band=i,side=side,step=move,kind=typ,discrepancy=[] if not move else [x if typ=='shrink' else x+move])))
 def key(x):return sha256(json.dumps(x).encode()).hexdigest()
 cases={key(t):t for t,y in trials};assert len(trials)==len(cases)==76
 frozen={k:{f.__name__:f(cases[k],points)for f in [priority,sweep]}for k in sorted(cases)}
 counts=Counter()
 for case,label in trials:
  k=key(case);r=frozen[k];r['truth']=label
  for f in ('priority','sweep'):
   assert r[f]==label['discrepancy'] or f=='priority' and label['kind']=='expand' and r[f]==[]
   counts[f+'/'+label['kind']+'/'+('match' if r[f]==label['discrepancy'] else 'miss')]+=1
 assert counts['priority/expand/miss']==11
 return frozen,dict(counts)

def basis(bands,points):
 # For each closed interval its two endpoints are positive and adjacent exterior points negative.
 lo=bands[0][0];hi=bands[-1][1];mandatory={}
 for i,(a,b)in enumerate(bands):
  for x,j,delta in ((a,0,1),(b,1,-1),(a-1,0,-1),(b+1,1,1)):
   if x<lo or x>hi:continue
   assert (i in points[x])==(a<=x<=b)
   pair=[a,b];pair[j]+=delta
   t=bands.copy();t[i]=tuple(pair)
   def hits(y):return [k for k,(l,h)in enumerate(t)if l<=y<=h]
   assert [y for y in points if hits(y)!=points[y]]==[x]
   assert set(hits(x))^set(points[x])=={i}
   mandatory.setdefault(x,[]).append(dict(index=i,replacement=pair,indices=hits(x)))
 for i,(a,b)in enumerate(bands):
  pos=[x for x in mandatory if i in points[x]];assert (min(pos),max(pos))==(a,b)
  others=[x for x in mandatory if i not in points[x]]
  assert max([lo-1]+[x for x in others if x<a])+1==a
  assert min([hi+1]+[x for x in others if x>b])-1==b
 assert len(mandatory)==27
 return dict(essential=mandatory,redundant=sorted(points.keys()-mandatory.keys()))
