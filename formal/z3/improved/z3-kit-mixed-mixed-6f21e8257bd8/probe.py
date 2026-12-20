"""Software controls not text controls."""
from build import *
import single_field1 as sf

def reorder(t,r):
 z=copy.deepcopy(r)
 if t in ('clocks','countries'):z['a'],z['b']=r['b'],r['a']
 elif t=='chain':
  # nodes are labels, not ordinals
  names={k:'test'+str(i) for i,k in enumerate(sorted(r['nodes']))}
  z['nodes']={names[k]:names.get(v,v) for k,v in reversed(list(r['nodes'].items()))}
  for e in z['entries']:e['to']=names[e['to']]
  z['entries'].reverse()
 elif t=='circle':z['steps'].append(dict(yes=[],no=[],otherwise='copy'))
 elif t=='power':
  for key in ('grants','acts'):
   z[key].reverse()
   for u in z[key]:u['actor']='test:'+u['actor']
 else:z['rows'].reverse()
 return z

def grid(t,d,r,slots):
 # Check interior integer substitutions by direct kit replay, independently of m.runs.
 f=list(m.fields(t,r));count=0
 for key,path,k in f:
  old=m.get(r,path)
  if type(old)!=int:continue
  for a,b in sf.alternatives(t,d,r,f,path,k):
   vset={j for j in (-100,-20,-3,-1,0,1,2,3,6,12,24,48,60,100,1000) if a<=j<=b}
   # Exact one-step changes and interior quartiles; includes large positive and negative shifts.
   vset.update({a,b,(3*a+b)//4,(a+3*b)//4})
   outcomes=set()
   for v in sorted(vset):
    rr=copy.deepcopy(r);node=rr
    for name in path[:-1]:node=node[name]
    node[path[-1]]=v;count+=1
    try:validate(t,d,rr)
    except ValueError:outcomes.add('invalid');continue
    ans=replay.replay(t,rr,d)[0]['eligible' if t=='impossible' else 'hit']
    outcomes.add('stable' if ans==slots else 'local' if bool(ans)==bool(slots) else 'global')
   assert len(outcomes)==1
 return count

def run():
 n=0;unique=set();c=Counter();hits=Counter();wrong=Counter()
 for s,b,u,i in zip(*(map(json.loads,P(k+'.jsonl').read_bytes().splitlines()) for k in ('sources','challenges','sensitivity')),ids,strict=True):
  assert s['original_id']==b['original_id']==u['original_id']==i
  t=s['template'];d=s['domain'];r=s['rules'];key=b['check_id'];orig=b['ranges']['base']
  if key not in unique:n+=grid(t,d,r,orig)
  unique.add(key)
  for side,z in [('base',r),('twin',s['twin'])]:
   zz=reorder(t,z);validate(t,d,zz);assert list(map(list,check(t,d,zz)))==b['ranges'][side];c[zz!=z]+=1
  for k,entry in u['slots'].items():
   path=b['releases'][k]['path']
   if entry['effect']=='global':
    v=entry['examples']['global'];new=m.changed(r,path,v);validate(t,d,new)
    assert bool(check(t,d,new))!=bool(orig);hits[t]+=1
    if b['releases'][k]['effect']!='global':wrong[t]+=1
 assert sum(hits.values())==717 and wrong=={'clocks':8}
 print('Grid substitutions',n,'on',len(unique),'distinct inputs; reorder changed arrays',dict(c),'existence-flip replays',dict(hits),'beyond short trials',dict(wrong))
if __name__=='__main__':run()
