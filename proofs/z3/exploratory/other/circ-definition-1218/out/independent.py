# proof-id: pf-885d95f5508c
# No solver. Enumerate proposed sets of statutory workers. Derive the firm's
# status from their count FIRST; check every individual's definition against it.
from itertools import product
for n in (14,15,16):
    kept=[]; tried=0
    for roster in product([0,1],repeat=n):
        tried+=1
        firm=sum(roster)>=15
        if all(member==firm for member in roster):
            kept.append((sum(roster),'barred' if firm else 'not barred here'))
    print(tried,'rosters checked:',kept)
    assert kept==[(0,'not barred here')]+([(n,'barred')] if n>=15 else [])
