"""Diagnostic mutants on two ticks, not a law reader."""
from itertools import product,combinations
from functools import lru_cache
import mixed_plain1 as m, schema, replay
from typed_controls1 import pair
D=[0,1];T='power'
def labels(rows,x):return {a['actor'] for a in rows if a['when'][0]<=x<=a['when'][1]}
def hits(r):
 return tuple(bool(labels(r['acts'],x)-labels(r['grants'],x)) for x in D)
def valid(t,d,r):
 assert (t,d)==(T,D);schema.validate(t,r)
def check(t,d,r):
 valid(t,d,r); bits=hits(r); y=m.runs(t,d,r)
 assert tuple(m.at(x,y) for x in d)==bits and y==tuple(map(tuple,replay.replay(t,r,d)[0]['hit']))
 return y

def mutants(r):
 # Output *pointwise*, not just a single existential bit.
 A=r['acts']; G=r['grants']; inventory={g['actor'] for g in G}
 def at(x):
  a=labels(A,x); g=labels(G,x)
  return dict(always_right=x==1 and bool(a-g),skip_first_act=bool(labels(A[1:],x)-g),
    no_window=bool(a-inventory),missing_all=bool(a) and not bool(a&g),
    no_join=bool(a) and (not g or bool(a-inventory)),
    ignore_act_window=bool({u['actor'] for u in A}-g),
    grant_all_if_present=bool(a) and not g,
    exclusive_end=bool(a-{u['actor'] for u in G if u['when'][0]<=x<u['when'][1]}),
    require_single=bool(a-g) and len(a)==1,
    reversed=bool(g-a),empty_is_hit=not a or bool(a-g),
    ignore_last_grant=bool(a-labels(G[:-1],x)))
 left,right=map(at,D)
 return {k:(v,right[k]) for k,v in left.items()}

def misses(r):
 want=hits(r);return {k for k,v in mutants(r).items() if v==want}

def pool():
 # Independent of supplied values. Canonical order: number of rows, combinations.
 rows=[dict(actor=a,when=w) for a in 'XY' for w in ([0,0],[1,1],[0,1])]
 for i,j in ((1,1),(1,2),(2,1),(2,2)):
  for a,g in product(combinations(rows,i),combinations(rows,j)):
   yield dict(acts=list(a),grants=list(g))

@lru_cache(None)
def cover(survivors):
 # Minimum-cardinality extra tests within the declared pool, after merging identical kill sets.
 todo=set(survivors); cases={}
 for r in pool():
  killed=frozenset(todo-misses(r))
  if killed:cases.setdefault(killed,r)
 for n in range(len(todo)+1):
  for sets in combinations(cases,n):
   if set().union(*sets)!=todo:continue
   return [dict(input=cases[s],expected=hits(cases[s]),kills=sorted(s)) for s in sets]
 raise ValueError('incomplete control pool')

def point_text(r,x):
 a=labels(r['acts'],x);g=labels(r['grants'],x)
 return f'At slot {x}, active labels {sorted(a)} have listed support {sorted(a&g)} and missing labels {sorted(a-g)}. This compares only the table.'

def challenge(r,w):
 # Swapping input and twin cannot pass a test tied to a predicted sign.
 z,b,path,x=pair(T,D,r); assert x==0
 def swapped(u,v):return not check(T,D,u) and m.at(x,check(T,D,v))
 assert swapped(z,b) and not swapped(b,z)
 both=misses(r)&misses(w); still=both&misses(z)&misses(b)
 extra=cover(tuple(sorted(still)))
 for e in extra:
  u=e['input'];check(T,D,u);assert e['expected']==hits(u)
  assert set(e['kills'])==still-misses(u)
 assert not still.difference(*(e['kills'] for e in extra))
 return dict(erased_clean=z,erased_fault=b,single_edit=path,predicted=[(False,False),(True,True)],
             swapped_rejected=True,pass_both=sorted(both),pass_four=sorted(still),supplement=extra)

def adversary(r):
 # Empty side is not schema-valid. Row deletion on the residual relation is diagnostic only.
 y=check(T,D,r);bits=hits(r);drops={}
 for k,rows in r.items():
  for j in range(len(rows)):
   z={**r,k:rows[:j]+rows[j+1:]};v=hits(z);valid_shape=bool(z[k])
   if valid_shape:check(T,D,z)
   else:
    try:schema.validate(T,z)
    except ValueError:pass
    else:raise AssertionError
   drops[k+str(j)]=dict(schema=valid_shape,after=v,change='global' if any(v)!=any(bits) else 'local' if bits!=v else 'none')
 names=sorted({u['actor'] for rows in r.values() for u in rows});mp={k:'r'+str(j) for j,k in enumerate(names)}
 z={k:[dict(u,actor=mp[u['actor']]) for u in reversed(rows)] for k,rows in r.items()}
 assert check(T,D,z)==y
 reflect={k:[dict(u,when=[1-u['when'][1],1-u['when'][0]]) for u in rows] for k,rows in r.items()}
 check(T,D,reflect);assert hits(reflect)==bits[::-1]
 # Enlarge domain by two empty slots. No new hits, no implicit coverage outside box.
 assert m.runs(T,[-1,2],r)==y and all(replay.point(T,r,x)['silent'] and not replay.point(T,r,x)['hit'] for x in [-1,2])
 return dict(drops=drops,renamed_reordered=True,reflected=hits(reflect),outer_empty=True)
