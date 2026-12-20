"""proofimp-z3-20261217-1635. Review only."""
from inputs import *
from credit import direct
from collections import Counter
import random,itertools
flag=direct()

def validate(e,x,y,v):
 assert (x,y)==(e['x'],e['y']) and type(x)==type(y)==int and x>=2 and y>=1 and e['op']=='bounded'
 assert flag(x,y) is v is e['b'] and e['answer']==('unsat' if v else 'sat')
 assert e['box']==e['erased']=='sat' and e['drops']==['sat']*3
 assert sorted(e['core'])==(sorted([f'a == {x}',f'b == {y}','And(a >= 1, a <= b)']) if v else [])
 d,=e['double'];r,=e['routing'];assert d['status']==d['second']==r['attempt']==e['answer']
 assert d['drop']==['sat','sat',e['answer']] and d['erased']==['sat']*2
 assert d['slots']==[f'{x} == slot_0',f'{y} == slot_1','1 == slot_2'] and sorted(d['core'])==(['bound0','bound1'] if v else [])

def test(e,x,y,v):
 validate(e,x,y,v)
 for bad in [dict(e,x=x+1),dict(e,y=y-1),dict(e,op='same'),dict(e,b=not v),dict(e,b=not v,answer='sat' if v else 'unsat')]:
  try:validate(bad,x,y,bad['b'])
  except AssertionError:pass
  else:raise AssertionError('missed drift')
 # Slot 2 is a numeral (floor), not an independent fact about the text.
 free={'x':[(1,y),(y+1,y)],'y':[(x,x),(x,x-1)],'both':[(1,1),(0,0)]}
 for t in free.values():assert [flag(*p)for p in t]==[False,True]
 assert not flag(y,y) and flag(y+1,y) and flag(0,y) and not flag(1,y)
 # Exact deletion lattice. An upper conflict requires both pins and the upper comparator.
 lattice=[]
 for bits in itertools.product([0,1],repeat=4):
  X,Y,L,U=bits;conflict=bool(v and X and Y and U)
  core=['a=x','b=y','a<=b'] if conflict else []
  model=None
  if not conflict:
   a=x if X else 1;b=y if Y else a
   assert (not X or a==x) and (not Y or b==y) and (not L or a>=1) and (not U or a<=b)
   model=[a,b]
  lattice.append(dict(keep=bits,model=model,conflict=core,changed=conflict!=v))
 assert all(lattice[k]['model'] is not None for k in [7,11,12])
 assert (lattice[13]['model'] is None)==v
 return dict(lattice=lattice,free=free,rejected=5,structural={'drop floor':v,'force floor above x':True,'drop upper':False,'transpose':y>x},
  grouped_drops=[lattice[k] for k in [7,11,12]],twins=dict(clean=[y,y,False],bad=[y+1,y,True],zero=[0,y,True],one=[1,y,False]))

def deck(fixtures):
 work=[]
 for i,(x,y,v,anchor) in fixtures.items():
  def add(label,a,b,w,pred,ref=None):
   text=f'example : check 2 {a} {b} = {str(w).lower()} := by decide'
   work.append(dict(id=i,label=label,predicted=pred,packet=[text,ref or (x,y)]))
  add('original',x,y,v,True)
  assert anchor['example']['token']+' := by decide'==work[-1]['packet'][0]
  add('sign only',x,y,not v,False)
  a=y if v else y+1
  add('operand only',a,y,v,False);add('operand and label',a,y,not v,False)
  add('both shifted',x+1,y+1,v,False)
  for u,w in [(0,True),(1,False),(y,False),(y+1,True)]:
   add('twin',u,y,w,True,(u,y));add('swapped',u,y,not w,False,(u,y))
 random.Random(85).shuffle(work);buf=b''.join(wire(t['packet'])+b'\n' for t in work)
 scores={}
 for method in ['arithmetic','pinned']:
  raw=subprocess.check_output([sys.executable,'-I','-B','judges.py',method],input=buf)
  for t,u in zip(work,raw.splitlines(),strict=True):
   assert u in [b'0',b'1'];t[method]=u==b'1'
  scores[method]=dict(rejected=sum(not t[method] and not t['predicted'] for t in work),false_alarm=sum(not t[method] and t['predicted'] for t in work),misses=Counter(t['label']for t in work if t[method] and not t['predicted']))
 assert scores['pinned']['rejected']==440 and scores['arithmetic']['rejected']==330 and not any(q['false_alarm'] for q in scores.values())
 return work,scores
