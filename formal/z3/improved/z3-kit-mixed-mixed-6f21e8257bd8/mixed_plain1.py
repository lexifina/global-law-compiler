"""Small language reductions, input after schema.check.
Only answers existential queries on producer arrays. NOT legal readings.
"""
import json,copy
from functools import lru_cache
from union_limits1 import difference,merge,at,compute
from impossible1 import meet
from plain_circle_a1 import compute as bool2,compile_step
from itertools import combinations

def enc(o):return json.dumps(o,sort_keys=True,separators=(',',':'))
def runs(t,d,r):return cached(t,*d,enc(r))
@lru_cache(8192)
def cached(t,l,h,text):
 r=json.loads(text); box=((l,h),)
 def cut(x,y):return difference(l,h,x,y)
 def intersection(x,y):return cut(x,cut(box,y))
 if t=='impossible':
  assert len(r['rows'])==2
  a,b=r['rows'];v=meet(l,h,*a,*b); return (v,) if v else ()
 if t=='countries':
  a,b=map(merge,[r['a'],r['b']]);assert r['mode'] in ('both','neither')
  return intersection(a,b) if r['mode']=='both' else cut(box,a+b)
 if t=='clocks':
  def win(c):
   s=c['start'];n=c['amount'];end=s+n if c['period']=='hour' else 24*(s//24+n+(not c['include_first']))-1
   return ((s,end+c['excluded_hours']),)
  return compute(l,h,'either',win(r['a']),win(r['b']))
 if t=='bands':
  rows=r['rows'];many=[p for a,b in combinations(rows,2) for p in intersection([a],[b])]
  return merge([*many,*cut(box,rows)])
 if t=='power':
  return merge(p for a in r['acts'] for p in cut([a['when']],[g['when'] for g in r['grants'] if a['actor']==g['actor']]))
 if t=='circle':
  assert (l,h)==(0,1)
  def step(z):
   return compile_step(dict(z,**{k:[list(pair) for pair in intersection(box,z[k])] for k in ('yes','no')}))
  points=bool2(tuple(map(step,r['steps'])))
  return merge((i,i) for i,y in enumerate(points) if len(y)!=1)
 if t=='chain':
  # Mark all nodes reaching a non-error sink. Complement is dead or cyclic.
  ok={'live','unknown'}
  for _ in r['nodes']:ok.update([u for u,v in r['nodes'].items() if v in ok])
  return merge(e['when'] for e in r['entries'] if e['to'] not in ok)
 assert t=='outcomes';rows=r['rows'];bad=[]
 for a,b in combinations(rows,2):
  if a['rank']==b['rank'] and a['answer']!=b['answer']:
   same=intersection([a['when']],[b['when']]);bad.extend(cut(same,[z['when'] for z in rows if z['rank']>a['rank']]))
 return merge(bad)

def fields(t,r):
 # (name, path, type) in register/lift naming. Endpoint pairs kept ordered.
 def iv(key,path):
  yield key+'_from',path+[0],'low';yield key+'_to',path+[1],'high'
 if t in ('bands','impossible'):
  for i,_ in enumerate(r['rows']):yield from iv(f'row{i}',['rows',i])
 if t=='countries':
  for s in 'ab':
   for i,_ in enumerate(r[s]):yield from iv(f'{s}{i}',[s,i])
 if t=='chain':
  for i,_ in enumerate(r['entries']):
   yield from iv(f'entry{i}',['entries',i,'when']);yield f'to{i}',['entries',i,'to'],'node'
  for i,k in enumerate(sorted(r['nodes']),3):yield f'edge{i}',['nodes',k],'edge'
 if t=='circle':
  for i,u in enumerate(r['steps']):
   for s in ('yes','no'):
    for j,_ in enumerate(u[s]):yield from iv(f'{s}{i}_{j}',['steps',i,s,j])
   yield f'flip{i}',['steps',i,'otherwise'],'fallback'
 if t=='outcomes':
  for i,u in enumerate(r['rows']):
   yield from iv(f'case{i}',['rows',i,'when']);yield f'effect{i}',['rows',i,'answer'],'text'
   if u['rank']:yield f'rank{i}',['rows',i,'rank',0],'rank'
 if t=='power':
  for k in ('acts','grants'):
   for i,_ in enumerate(r[k]):
    yield from iv(k+str(i),[k,i,'when']);yield k+str(i),[k,i,'actor'],'text'
 if t=='clocks':
  for s in 'ab':
   for k,j in zip(('start','excluded_hours','amount','period','include_first'),('start','excluded_hours','amount','days','first')):yield s+j,[s,k],k

def get(r,p):
 for k in p:r=r[k]
 return r

def changed(r,p,v):
 out=copy.deepcopy(r);get(out,p[:-1])[p[-1]]=v;return out

def releases(t,d,r,validate,check=runs):
 # Constructive trials, NOT an exhaustive enumeration of all freed values.
 # Keep box, shape and field types; respect partitions and cross-field checks.
 l,h=d;f=list(fields(t,r));ints={l,h};texts={'new'};ranks={0}
 for _,p,k in f:
  v=get(r,p)
  if type(v)==int:ints.add(v)
  if k=='rank':ranks.add(v)
  if k=='text':texts.add(v)
 orig=runs(t,d,r);out={}
 def candidates(k):
  if k in ('node','edge'):return sorted(r['nodes'])+(['live','unknown','dead'] if k=='edge' else [])
  if k=='text':return sorted(texts)
  if k=='fallback':return ['copy','invert']
  if k=='period':return ['day','hour']
  if k=='include_first':return [True,False]
  return sorted({n+a for n in (ranks if k=='rank' else ints) for a in [-1,0,1]})
 for name,path,k in f:
  trials=0;first=point=flip=None
  for v in candidates(k):
   if v==get(r,path):continue
   u=changed(r,path,v)
   try:validate(t,d,u)
   except ValueError:continue
   trials+=1;res=check(t,d,u);result=[v,res]
   if not first:first=result
   if orig!=res and not point:point=result
   if bool(orig)!=bool(res):flip=result;break
  out[name]=dict(path=path,old=get(r,path),tested=trials,best=flip or point or first,
    effect='global' if flip else 'local' if point else 'stable' if first else 'none')
 return out
