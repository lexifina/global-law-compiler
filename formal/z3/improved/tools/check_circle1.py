"""Post-run challenge. No Z3 dependencies. For the Boolean scenario controls only.
At x in {0,1}, guard endpoint order types relative to fixed 0,1 need one additional
representative on each exterior side. A free interval can pick an ordered equal pair.
Distinctness doesn't matter: no comparisons of endpoints except low<=high.
When all locks are absent, erasure permits both directions iff there is a guard;
when the axis is free, picking x=0 suffices for both constructions.
"""
import hashlib,json,sys,collections
from pathlib import Path as P
assert __debug__
def read(f):return json.loads(P(f).read_text())
def status(b):return ['unsat','sat'][b]
def verify(plan,zs):
 n=0;assert set(plan)==set(zs)
 for k,r in plan.items():
  z=zs[k];rules=r['steps']; cells={}; bits={}
  for j,row in enumerate(rules):
   bits['flip'+str(j)]=int(row['otherwise']=='invert')
   for side in ['yes','no']:
    for n0,(a,b) in enumerate(row[side]):
     assert a in (0,1) and b in (0,1) and a<=b
     cells[f'{side}{j}_{n0}']=(a,b)
  def hole(x,free):
   for name,(lo,hi) in cells.items():
    def options(s,v):return [-1,0,1,2] if name+s in free else [v]
    if not any(a<=b and not a<=x<=b for a in options('_from',lo) for b in options('_to',hi)):return False
   return True
  def stable(x):
   # Find LAST active override and apply only parity after the override.
   later=0
   for j in reversed(range(len(rules))):
    for label,c in [('yes',1),('no',0)]:
     if any(a<=x<=b for a,b in rules[j][label]):return [c^later]
    later^=bits[f'flip{j}']
   return [] if later else [0,1]
  assert [stable(x) for x in [0,1]]==r['expected_fixed_points']
  expect=dict(background='sat',hit=status(any(hole(x,[]) for x in [0,1])),unique=status(any(not hole(x,[]) for x in [0,1])))
  for x in (0,1):
   for i in [0,1]:expect[f'{x}:'+str(bool(i)).lower()]=status(i in stable(x))
  for flag in ('True','False'):
   expect[f'erase:{flag}:hit']='sat';expect[f'erase:{flag}:unique']=status(bool(cells))
  for flag in ['lower','upper']:expect['drop:'+flag]='sat'
  for f in bits:expect['drop:'+f]=expect['hit']
  for name in cells:
   pair=[name+s for s in ['_from','_to']]
   for t in pair:expect['drop:'+t]=status(any(hole(x,[t]) for x in [0,1]))
   expect['free-pair:'+name]=status(any(hole(x,pair) for x in [0,1]))
  assert expect==z,(k,expect,z);n+=len(z)
 return n
plan=read('plan.json');zs=read('observations.json');n=verify(plan,zs)
# Confirm that checker fails when any one answer per control column is corrupted.
for k,z in zs.items():
 for name,old in z.items():
  z[name]=status(old=='unsat')
  try:verify({k:plan[k]},{k:z})
  except AssertionError:pass
  else:raise RuntimeError((k,name))
  z[name]=old
m=list(map(json.loads,P('manifest.jsonl').read_text().splitlines()));assert [a['original_id'] for a in m]==read('group.json')['ids']
tables=collections.defaultdict(list)
for a in m:
 k=a['variants']['original'];assert a['fixed_points']==plan[k]['expected_fixed_points']
 assert a['action']=='retire' and a['new_id'] is None and a['before']==a['after']
 assert not a['after']['q'] and not a['after']['excellent'] and a['after']['failed']
 assert a['check_id']=='plain:bool2:'+k and all(a['global_results'][name]==zs[v]['hit'] for name,v in a['variants'].items())
 tables[str(a['fixed_points'])].append(a['original_id'])
print('Tables (same fixed sets at both points), count, first inventory reference:')
for t,li in tables.items():print(t,len(li),li[0])
print('Manifest rows',len(m),'direct tags checked',n,'single-status faults rejected',n)
