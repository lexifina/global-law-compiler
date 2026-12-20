# proof-id: pf-bd10493db7ac
"""Offline finite proof. Iterate proposed *counts*, not employer status.
For a fixed employer classification all membership bits are determined by
relationships, so only the induced count can be consistent. independent.py
checks this reduction without assuming it at 14, 15 and 16.
"""
from itertools import product

def census(n, *, service=None, ordinary=False, factual=False, payroll=False,
           seed=False, second=False, person=True, commerce=True, excluded=False,
           agent=False, other=False, question=True, outside=False):
    if service is None: service=n
    out=[]
    for k in range(n+1):
        total=n if payroll else service if factual else k
        h=not excluded and (agent or (person and commerce and total>=15))
        members=[i<service and (ordinary or h or (i==0 and second)) for i in range(n)]
        if sum(members)!=k or (seed and not members[0]): continue
        c=h or other
        out.append(tuple(map(int,(h,k,c,(question and c) or outside))))
    return out
zero=(0,0,0,0); yes=(1,15,1,1); both=[zero,yes]
for n in range(1,18):
    expected=[zero]+([(1,n,1,1)] if n>=15 else [])
    assert census(n)==expected and census(n,factual=True)==expected[-1:]
    assert census(n,ordinary=True)==([(0,n,0,0)] if n<15 else expected[-1:])
assert census(15,seed=True)==[yes] and not census(14,seed=True)
assert census(15,second=True)==[(0,1,0,0),yes]
assert census(15,service=14)==[zero]==census(15,service=14,factual=True)
assert census(15,service=14,payroll=True)==[(1,14,1,1)]
for change in [dict(person=False),dict(commerce=False),dict(excluded=True)]:
    assert census(15,**change)==[zero]
assert census(15,agent=True)==[yes]
assert census(15,other=True)==[(0,0,1,1),yes]
assert census(15,question=False)==[zero,(1,15,1,0)]
assert census(15,outside=True)==[(0,0,0,1),yes]
assert {b for a,b in product(census(40),census(15)) if a[0]}==set(both)
print('Offline count proof:',census(15),'sizes 1..17 and counterexamples OK')

def years(mode,n):
    pairs=[]
    for k,l in product(range(16),range(n+1)):
        h25=k>=15
        for h26 in (False,True):
            previous=15*int(h26) if mode=='today' else k
            if h26!=(l>=15 or previous>=15): continue
            if k!=15*(mode=='facts' or h25): continue
            if l!=n*(mode=='facts' or h26): continue
            pairs.append(str(int(h25))+str(int(h26)))
    return sorted(pairs)
assert years('worked',15)==['00','01','11']
assert years('today',15)==['00','01','10','11']
assert years('facts',15)==['11']
assert years('worked',14)==['00','11']
print('Offline annual proof:',years('worked',15),'alternative readings OK')
