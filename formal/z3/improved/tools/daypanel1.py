"""proofimp-z3-20261217-1435.
Synthetic day cut panels. Probe = rerun all singleton requests on ONE distinct
replacement day. Goal: tell apart any two *different* supplied upper marks in
the same comparison class even if k-1 probes go missing. Not source evidence.
"""
from collections import Counter
from itertools import combinations
from peer_cover1 import Batch,wire,H
from impossible1 import meet
assert __debug__

def solve(db,name,classes,k):
    # Each class is an alphabet of allowed endpoints; repeat marks are aliases.
    groups=[sorted(set(g)) for g in classes]
    assert type(k)==int and k>0 and all(type(d)==int and d>=0 for g in groups for d in g)
    tasks=sorted({(d,e) for g in groups for d,e in zip(g,g[1:])},key=lambda t:(t[1],t[0]))
    if not tasks:raise ValueError('no distinct marks')
    # A day t separates d from e precisely on (d,e]. Consecutive pairs
    # suffice since every longer span contains a consecutive one. Within
    # each cell, identical incidence. Truncate each capacity at k: repeated
    # incidence beyond that cannot improve a lower-bound cover.
    marks=sorted(set().union(*groups)); slots=[]
    for l,h in zip(marks,marks[1:]):
        slots.extend(range(max(l,h-k)+1,h+1))
    incidence={t:tuple(i for i,x in enumerate(slots) if t[0]<x<=t[1]) for t in tasks}
    # Rightmost greedy with earliest deadlines; independent solver checks optimum.
    chosen=set();impossible=[]
    for task,vs in incidence.items():
        if len(vs)<k:impossible.append(task);continue
        for i in reversed(vs):
            if len(chosen.intersection(vs))>=k:break
            chosen.add(i)
    n=len(slots); variables=['p%d'%i for i in range(n)]
    def count(vs):
        terms=[f'(ite {variables[i]} 1 0)' for i in vs]
        return terms[0] if len(terms)==1 else '(+ '+' '.join(terms)+')'
    def fixed(s):return '(and '+' '.join(p if i in s else '(not '+p+')' for i,p in enumerate(variables))+')'
    constraints=[f'(>= {count(vs)} {k})' for vs in incidence.values()]
    db.section(name+':domain',n,[],[('background',fixed(set()),'sat')])
    if impossible:
        assert all(e-d<k for d,e in impossible)
        db.section(name,n,constraints,[('too few days','true','unsat')])
        return dict(k=k,tasks=tasks,capacity_failure=impossible)
    panel=sorted(slots[i] for i in chosen);m=len(panel)
    assert len(set(panel))==m
    tests=[('feasible',fixed(chosen),'sat'),('strictly cheaper',f'(< {count(range(n))} {m})','unsat')]
    pairs=sorted({t for g in groups for t in combinations(g,2)})
    # Replay via actual closed-row program, not by testing the cut inequalities.
    def different(t,x):
        def response(d):return bool(meet(0,marks[-1]+1,x,x,0,d))
        return response(t[0])!=response(t[1])
    hits={t:[x for x in panel if different(t,x)] for t in pairs}
    assert min(map(len,hits.values()))>=k
    critical=[]
    for i in sorted(chosen):
        x=slots[i];pair=next(t for t,h in hits.items() if len(h)==k and x in h)
        lost=[v for v in hits[pair] if v!=x];assert len(lost)==k-1
        assert all(not different(pair,y) for y in panel if y not in lost+[x])
        critical.append(dict(omit=x,erase=lost,confuse=pair))
        tests.append(('omit '+str(x),fixed(chosen-{i}),'unsat'))
    db.section(name,n,constraints,tests)
    return dict(k=k,tasks=tasks,slots=slots,minimum=m,panel=panel,distinct_pairs=len(hits),critical=critical)
