# proof-id: pf-ec173a5a6da4
# No SMT. Work backwards from assigned caps in units F/100.
from itertools import product
print('D minus B (units F/100); cap assignments and calculated annual rates')
for d in (0,49,50,51,75,99,100,101):
    valid=[]
    for u,v in product((50,100),repeat=2):
        paid=[max(0,c-d) for c in (u,v)]
        if (u==50)==bool(paid[1]) and (v==50)==bool(paid[0]):
            valid.append(((u,v),paid))
    print(d, valid)
    if len(valid)!=(2 if 50<=d<100 else 1): raise ValueError(d)
    if d==50 and sorted(p for c,p in valid)!=[[0,50],[50,0]]: raise ValueError(valid)
