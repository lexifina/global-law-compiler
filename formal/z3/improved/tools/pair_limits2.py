"""Extend pair_limits1 to typed reference pairs.
Permit multiple questions on identical files only in different edition/unit scopes.
Retain all constraints of the rotation test within each scope. No source text read.
"""
from pathlib import Path
from hashlib import sha256
assert __debug__
path=Path('../tools/pair_limits1.py');src=path.read_bytes()
assert sha256(src).hexdigest()=='de0d8f4331891285a6270dcf4f09c1d3a47d8f6563bf5b88d4f79962e038bc9c'
s=src.decode()
def patch(a,b):
 global s
 assert s.count(a)==1
 s=s.replace(a,b)
patch("assert b['sha'] not in seen;seen.add(b['sha']);", """scope=(q['edition'],q['unit'])
 assert (b['sha'],scope) not in seen;seen.add((b['sha'],scope));""")
patch("(Q[i]['doc']['sha'],meta[i]['language'])", "(Q[i]['doc']['sha'],meta[i]['language'],Q[i]['edition'],Q[i]['unit'])")
patch('second_hashes=len(seen)', 'second_hashes=len({v for v,w in seen}),typed_second_hashes=len(seen)')
ns={'__name__':'__main__'}
exec(compile(s,str(path)+'+typed','exec'),ns)
# Cache returning the first answer for a pair, ignoring the question. Compare
# collisions both as typed objects and as complete outputs, including axis.
import collections as C,itertools as I
Q,ids,meta,pack,save=[ns[k] for k in ('Q','ids','meta','pack','save')]
classes=C.defaultdict(list); contrasts=[]; stats=C.Counter()
for i in ids:classes[pack([Q[i]['doc'],Q[i]['second']])].append(i)
assert len(classes)==len({(Q[i]['doc']['sha'],Q[i]['second']['sha']) for i in ids})
def value(i):
 q=Q[i];l,h=q['domain'];x,y=meta[i]['marks'];assert l<=x<=h and l<=y<=h
 return dict(marks=[x,y],axis=[l,h],table=[[x],[y]] if x!=y else [[],[]],hit=x!=y)
def err(j,i):
 v,w=value(j),value(i);same=v['marks']==w['marks'] and v['axis']==w['axis']
 assert (meta[i]['plain_key']==meta[j]['plain_key'])==same
 return {k:v[k]!=w[k] for k in w}
for group in classes.values():
 assert len({(Q[i]['edition'],Q[i]['unit']) for i in group})==len(group)
 for i in group:
  assert not any(err(i,i).values());stats['stable_replays']+=1
 if len(group)==1:continue
 stats['untyped_collisions']+=1
 for j,i in I.permutations(group,2):
  # Check full tables by literal membership; no reliance on question ids or the global bit.
  def direct(k):
   q=Q[k];l,h=q['domain'];a,b=[{x for x in range(l,h+1) if [x,x] in q['rules'][s]} for s in 'ab']
   assert len(a)==len(b)==1
   return [sorted(a-b),sorted(b-a)]
  x,y=direct(j),direct(i);e=err(j,i)
  assert e['table']==(x!=y) and e['hit']==(any(x)!=any(y))
  stats['substitutions']+=1;stats.update(e)
  contrasts.append(dict(cached=j,requested=i,before=value(i),received=value(j),changed=e,
    scopes=[[Q[k]['unit'],sha256(Q[k]['edition'].encode()).hexdigest()] for k in (j,i)]))
stats['raw_pairs']=len(classes)
save('typed_pairs.json',pack(dict(stats=stats,attacks=contrasts)))
print('Untyped substitution vs self',dict(stats))
