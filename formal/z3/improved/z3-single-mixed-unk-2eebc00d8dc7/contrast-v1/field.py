"""Unary partitions, not arbitrary substitutions in solver syntax.
Remove one cell. Derive representatives solely from its context and type. Split integer
order at fixed peers (also ±1 for skip/coverage), equality at each residual name.
"""
from itertools import chain,product
import sys,collections
from pathlib import Path
sys.path.insert(0,str(Path('../../../../../formal').resolve()))
import logic,single
from functools import lru_cache

@lru_cache(None)
def decide(o,v):
    try: a=logic.typecheck(o,list(map(list,v)))
    except ValueError:return None
    return single.script(o,a)

def answer(o,r):return decide(o,tuple(map(tuple,r)))

def split(o,r,i,j):
    flat=[v for a,row in enumerate(r) for b,v in enumerate(row) if (a,b)!=(i,j)]
    if o in ('dup','repeat','omit','absent','sets','subset'):
        free='fresh'
        while free in flat: free+='1'
        return 'equality',sorted(set(flat)|{free})
    if o=='clash':return 'polarity',['must','forbid']
    if o=='balance':return 'prefix failure or unmatched vs balanced',['(', '()']
    if o=='length':return 'decimal length 4 vs other',['0','0000']
    if o=='date':return 'Gregorian validity on YYYY-MM-DD',['1900-02-29','2000-02-29']
    if o=='weekday':
        if not i:return None
        return 'weekday index',list(map(str,range(7)))
    if o=='fixed':
        n=len(r[0]);return 'all fixed references and constants',['T','F']+[str(k) for k in range(-n,n+1) if k]
    if o=='sat':
        names={abs(int(x)) for x in flat}; names.add(next(x for x in range(1,1001) if x not in names))
        return 'literal sign and variable equality',sorted({str(k*s) for k in names for s in (-1,1)})
    if o in ('both','neither'):return 'bit',['0','1']
    if o=='defeat' and j%2:return 'sign',['-1','1']
    if o in ('cycle','reach','diff'):
        if o=='diff':
            if j%3==2:return None
            flat=[t for k,t in enumerate(r[0]) if k!=j and k%3!=2]
        return 'node equality',sorted(set(flat)|{str(max(map(int,flat))+1)})
    if o=='sum':
        if i:return None
        cuts={sum(map(int,flat))}
    elif o=='product':
        if j!=4:return None
        p,b,d,k=map(int,flat);cuts={p*b**k//d**k}
    elif o=='short':cuts={0}
    else:
        assert o in ('gt','floor','limit','capacity','skip','empty','gap','overlap','outside','defeat')
        cuts=set(map(int,flat))|{0}
    # include neighbours of every ±1 cut as well; canonical bounded numbers only
    rep={str(t+d) for t in cuts for d in range(-2,3)}|{'-9999999999999','99999999999999'}
    return 'integer cut and neighbour',sorted(rep,key=int)

def one(o,r):
    answers=answer(o,r);assert answers is not None
    for i,row in enumerate(r):
        for j,w in enumerate(row):
            dom=split(o,r,i,j)
            if dom is None:continue
            title,reps=dom
            trials={}
            for v in reps:
                z=[x[:] for x in r];z[i][j]=v
                trials[v]=answer(o,z)
            assert answers in trials.values()
            if (not answers) in trials.values():
                v=next(t for t,b in trials.items() if b== (not answers))
                twin=[x[:] for x in r];twin[i][j]=v
                return dict(at=[i,j],domain=title,reps=trials,insert=v),twin
    # For equal lengths, no position assignment or token substitution can make an omission.
    # Free inclusion of the first left token. Also partition its possible value separately.
    assert o=='omit' and len(r[0])==len(r[1]) and not answers
    twin=[r[0][1:],r[1]];assert answer(o,twin)
    title,reps=split(o,r,0,0)
    d={v:answer(o,[[v]+r[0][1:],r[1]]) for v in reps};assert set(d.values())=={False}
    return dict(at=[0,0],domain=title,reps=d,insert=None,optional_presence=[True,False]),twin
