"""Exact one-slot sensitivity in mixed_plain1 profile.
Takes the original validated arrays, not legal inputs. See NOTES.md for completeness.
"""
import mixed_plain1 as m
from collections import Counter
# Same mark/successor decomposition as axis_impossible1 (its CLI runs on import).
def partitions(l,h,marks):
 stops=sorted({l,h+1}|marks|{v+1 for v in marks})
 return [(u,v-1) for u,v in zip(stops,stops[1:])]
MAX=10**30-1

def alternatives(t,d,r,f,path,k):
 old=m.get(r,path)
 def labels(values):
  for v in sorted(set(values)):
   if v!=old:yield v,v
 if k=='node':yield from labels(r['nodes']);return
 if k=='edge':yield from labels([*r['nodes'],'live','unknown','dead']);return
 if k=='fallback':yield from labels(['copy','invert']);return
 if k=='period':yield from labels(['day','hour']);return
 if k=='include_first':yield from labels([True,False]);return
 if k=='text':
  names={m.get(r,p) for _,p,j in f if j==k};assert 'new' not in names
  yield from labels(names|{'new'});return
 assert type(old)==int
 l,h=d;events={l,h+1};marks={old,0,1}
 if k in ('low','high'):
  # Moving cut is v (low) or v+1 (high). Add the old cut too for set equality.
  for _,p,j in f:
   if j in ('low','high'):
    n=m.get(r,p);events.add(n+(j=='high'));marks.add(n)
  offsets=[int(k=='high')]
 elif k=='rank':
  assert len(r['order'])==1
  marks.update(m.get(r,p) for _,p,j in f if j==k);offsets=[]
 else:
  assert t=='clocks' and k in ('amount','start','excluded_hours')
  for side in 'ab':
   c=r[side];assert c['period']=='hour'
   end=c['start']+c['amount']+c['excluded_hours']+1
   events.update([c['start'],end])
   if path[0]==side:offsets=[end-old]+([0] if k=='start' else [])
 for delta in offsets:marks.update(v-delta for v in events)
 markset={v for v in marks if -MAX<=v<=MAX}
 cuts=list(partitions(-MAX,MAX,markset))
 assert cuts[0][0]==-MAX and cuts[-1][1]==MAX and all(x[1]+1==y[0] for x,y in zip(cuts,cuts[1:]))
 for a,b in cuts:
  assert a<=b and (a==b or all(not a<=v<=b for v in markset))
  if a!=old:yield a,b

def profile(t,d,r,validate,check):
 orig=m.runs(t,d,r);f=list(m.fields(t,r));out={}
 for key,path,k in f:
  def test(v):
   u=m.changed(r,path,v)
   try:validate(t,d,u)
   except ValueError:return 'invalid'
   y=check(t,d,u)
   return 'global' if bool(y)!=bool(orig) else 'local' if y!=orig else 'stable'
  counts=Counter();examples={};n=0
  for a,b in alternatives(t,d,r,f,path,k):
   effect=test(a);n+=1
   if a!=b:assert test(b)==test((a+b)//2)==effect
   counts[effect]+=b-a+1 if type(a)==int else 1
   examples.setdefault(effect,a)
  if type(m.get(r,path))==int:assert sum(counts.values())==2*MAX
  best=next((k for k in ['global','local','stable'] if counts[k]),'none')
  out[key]=dict(effect=best,classes=n,counts=dict(counts),examples=examples)
 return out

def main(create):
 from build import check,validate,ids,m,P,json
 out=[];summary=Counter();diff=Counter();cache={};zero=[]
 for s,c in zip(map(json.loads,P('sources.jsonl').read_bytes().splitlines()),map(json.loads,P('challenges.jsonl').read_bytes().splitlines()),strict=True):
  t=s['template'];d=s['domain'];r=s['rules'];key=m.enc([t,d,r]);i=s['original_id'];assert i==c['original_id']
  if key not in cache:cache[key]=profile(t,d,r,validate,check)
  p=cache[key];assert set(p)==set(c['releases'])
  for k,v in p.items():
   old=c['releases'][k]['effect'];effect=v['effect'];summary[effect]+=1
   if old!=effect:diff[t+'/'+old+'/'+effect]+=1
  if all(v['effect']!='global' for v in p.values()):zero.append(i)
  out.append(dict(original_id=i,slots=p))
 assert [u['original_id'] for u in out]==ids
 for fname,records in [('sensitivity.jsonl',out),('sensitivity-total.json',[dict(best=summary,upgrades=diff,no_single_flip=zero,unique=len(cache))])]:
  data=''.join(m.enc(x)+'\n' for x in records).encode()
  if create:
   with open(fname,'xb') as fp:fp.write(data)
  else:assert data==P(fname).read_bytes()
 print('All one-slot classes:',summary,'trial upgrades',diff,'no existence flip',len(zero))
if __name__=='__main__':
 import sys
 assert __debug__ and sys.argv[1:] in ([],['--create'])
 main(bool(sys.argv[1:]))
