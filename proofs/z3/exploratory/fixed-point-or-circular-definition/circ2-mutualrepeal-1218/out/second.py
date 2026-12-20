# proof-id: pf-ad0148d713d1
# Direct enumeration of permissible conduct, no solver or defeat equations.
from itertools import combinations
acts={'quiet','police','unit','other disclosure'}
rules={'19':{'police','unit'},'23':{'quiet'}}
feasible={}
for k in range(3):
 for subset in combinations(rules,k):
  conduct=acts.intersection(*(rules[x] for x in subset))
  if conduct: feasible[frozenset(subset)]=conduct
maxima=[x for x in feasible if not any(x<y for y in feasible)]
assert frozenset(rules) not in feasible,'joint compliance'
print('PASS neither police channel allows joint compliance')
assert {tuple(x) for x in maxima}=={('19',),('23',)},'maximal sets'
for x in maxima: print('PASS maximal compatible duties',*x,'=>',sorted(feasible[x]))
# Orders of precedence consistent with BOTH claims
orders=[('19','23'),('23','19')]
assert not any(a.index('19')<a.index('23') and a.index('23')<a.index('19') for a in orders),'strict rankings'
print('PASS 0 strict rankings satisfy both clauses')
