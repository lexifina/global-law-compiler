"""Concrete replay of every pinned SAT model."""
import json
assert __debug__
reasons={
 'ignore_window':'The grant starts at 1. It cannot support its own actor at 0.',
 'ignore_label':'At 0 the grant is active, but it is for actor 1 rather than actor 0.',
 'skip_row':'At 0 the first active row lacks support. Skipping it hides the hit.',
 'invert_support':'At 0 the active actor has support. Reversing membership invents a hit.',
 'ignore_activity':'At 0 the unsupported row has not started. It starts at 1.',
 'ignore_box':'At 0 the row is active but the domain starts at 1.',
 'drop_first':'The first actor lacks support at 0. A search confined to 1 misses the hit.',
 'drop_coverage':'At 1 the second actor is listed but inactive as a grantee; a time-blind lookup misses the hit.',
 'subset_without_invariant':'The incoming grant has a different label. A prior claim of active support without inventory membership stays inconsistent.',
 'background_clean':'At 1 the second actor is supported; both slots are covered.',
 'background_fault':'At 1 the second actor is not listed; only the first slot is covered.'}
seen=set()
for item in json.load(open('cache.json'))['queries'].values():
 if item['answer']!='sat':continue
 w=item['witness']; name=item['name']; assert name not in seen;seen.add(name)
 x=w['x']; p=w['p']; q=w['q'];a=w['a'];b=w['b']
 def active(start,end):
  assert w[start]<=w[end];return x in range(w[start],w[end]+1)
 window=active('c','d'); act=active('e','f'); box=active('l','h')
 support={a} if p else set()
 if window:support.add(b)
 union=lambda on,allowed,inside:inside and (q or (on and not allowed))
 hit=union(act,p,box);m=w['m'];v=w['v'];u=w['u']
 actual=x in {k for k,y in enumerate([u,v]) if not y}; lookup=(x==1 and not m)
 tests=dict(ignore_label=(a in support)!=(p or window),ignore_window=(a in support)!=(p or a==b),
  skip_row=hit!=(box and q),invert_support=hit!=union(act,not p,box),ignore_activity=hit!=union(True,p,box),
  ignore_box=hit!=union(act,p,True),drop_first=not u and m==v and actual!=lookup,
  drop_coverage=u and m and not v and actual!=lookup,
  subset_without_invariant=(w['r'] or (window and a==b)) and not (w['s'] or a==b),
  background_clean=u and m and v and not actual and not lookup,
  background_fault=u and v==m and actual and lookup)
 assert tests[name];print(name+': '+reasons[name])
assert seen==set(reasons)
