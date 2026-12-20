"""Synthetic metadata test. For a group with
addresses.jsonl, suppose an address has stable features within an explicit
namespace. Each prefix promises only a count and pinned decisions, not labels
at all positions. Minimize EXTRA address inspections (all features at once).
No inferred identity of documents or interpretations. No legal conclusions.
"""
from itertools import combinations
from collections import defaultdict,Counter
from functools import lru_cache
from math import prod
from pathlib import Path
import sys,json,gzip
from peer_cover1 import Batch,components,H,wire
assert __debug__

def frames(mode):
    rows={r['id']:r for r in json.load(gzip.open('sources.json.gz'))['rows'] if r['unit']=='table row'}
    labels={};pins=set();cs=defaultdict(set)
    for x in map(json.loads,open('addresses.jsonl')):
        for r in x['rows']:
            src=rows.pop(r['id'])['doc'];ns=(src['cc'],src['act_id'],src['lang'])
            def name(a):return (*ns,r['feature'],a)
            a=r['order'];k=r['k'];V=tuple(sorted(map(name,a)))
            cs[V,k].add(r['id'])
            for j,t in enumerate(a):
                if labels.setdefault(name(t),j<k)!=(j<k):raise ValueError('unstable role within namespace')
            pins.update(map(name,[r['original'],r['twin']]))
            if mode=='extra_pin':pins.update(map(name,r['worked']))
    assert not rows
    return labels,pins,cs

def alternatives(C,L,P,cs):
    # A flip is a symmetric difference from the intended table. Every table
    # must lose as many members as it gains. Exhaust every subset in each
    # connected component of free feature bits. No cross-component equations.
    local=[]
    for V,k in cs:
        assert sum(L[v] for v in V)==k
        U=set(V)-P
        if U&C:
            assert U<=C
            local.append((U,sum(L[v] for v in U)))
    assert len(C)<=18, 'use a larger-instance method'
    keys=sorted(C);out=[]
    for size in range(1,len(keys)+1):
        for t in combinations(keys,size):
            f=set(t)
            if all(sum(L[v]^(v in f) for v in U)==j for U,j in local):out.append(t)
    return out

def address(x):return x[:3]+x[4:]

def kernel(changes):
    # It suffices and is necessary to intersect every inclusion-minimal
    # nonempty support projected to address (changes in any role count).
    edges={}
    for t in sorted(changes,key=lambda t:(len(t),t)):
        A=frozenset(map(address,t))
        if not any(e<=A for e in edges):
            edges={e:r for e,r in edges.items() if not A<e}
            edges[A]=t
    return edges

def minimum(edges):
    @lru_cache(None)
    def rec(rest):
        if not rest:return ()
        pivot=min(rest,key=lambda e:(len(e),sorted(e)))
        return min(((v,)+rec(frozenset(e for e in rest if v not in e)) for v in sorted(pivot)),key=lambda t:(len(t),t))
    return sorted(v for C in components(set().union(*edges),edges)
                  for v in rec(frozenset(e for e in edges if C&e)))

def count(xs):return '(+ 0'+''.join(f' (ite {x} 1 0)' for x in xs)+')'
def either(xs):return '(or false'+''.join(' '+x for x in xs)+')'
def both(xs):return '(and true'+''.join(' '+x for x in xs)+')'
def lit(x,b):return x if b else f'(not {x})'

def queries(batch,mode,L,P,cs,edges,plan):
    # Check sufficiency separately, against the raw count constraints, not
    # the enumeration or the cover graph. Variables are feature bits.
    V=sorted(L); var={t:f'p{i}' for i,t in enumerate(V)}
    eq=lambda t:lit(var[t],L[t]); clean=both(map(eq,V))
    pins=[eq(v) for v in sorted(P)]
    counts=sorted(set(f'(= {count(var[t] for t in B)} {k})' for B,k in cs))
    extra=both(eq(v) for v in V if address(v) in plan)
    tests=[('intended',clean,'sat'),('other','(not '+clean+')','sat' if edges else 'unsat'),
        ('agreement insufficient',f'(and {extra} (not {clean}))','unsat')]
    # Negate completeness of the projected support list. Any nontrivial
    # assignment has to flip at least one WHOLE listed edge (in addresses).
    changed={a:either(lit(var[v],not L[v]) for v in V if address(v)==a) for a in set(map(address,V))}
    present=either(both(changed[a] for a in sorted(e)) for e in edges)
    tests.append(('unlisted',f'(and (not {clean}) (not {present}))','unsat'))
    batch.section(mode+'/worlds',len(V),pins+counts,tests)
    hidden=sorted(v for v in V if v not in P and address(v) not in plan)
    batch.section(mode+'/without-counts',len(V),pins,[('agreement insufficient',f'(and {extra} (not {clean}))','sat' if hidden else 'unsat')])
    # Lower bounds component by component; dimensions not in an edge
    # cannot buy a cheaper cover. SMT allows every subset, including ties.
    for j,C in enumerate(components(set().union(*edges),edges)):
        y={a:f'p{i}' for i,a in enumerate(sorted(C))};d=count(y.values())
        eqs=[either(y[v] for v in sorted(e)) for e in edges if C&e]
        witness=both(lit(x,a in plan) for a,x in y.items()); k=len(set(plan)&C)
        batch.section(mode+'/cover/'+str(j),len(C),eqs,[('background','true','sat'),
            ('plan',f'(and {witness} (= {d} {k}))','sat'),('smaller',f'(< {d} {k})','unsat')])
    return hidden

def panel(mode,batch):
    L,P,cs=frames(mode);free=set(L)-P
    parts=list(components(free,[set(V)-P for V,k in cs]))
    alts=[alternatives(C,L,P,cs) for C in parts]
    edges=kernel([s for changes in alts for s in changes]);plan=minimum(edges)
    S=set(plan); assert all(e&S for e in edges)
    for t in edges.values():
        assert P.isdisjoint(t) and all(sum(L[v]^(v in t) for v in V)==k for V,k in cs)
    omit=[]
    for a in plan:
        t=next(t for e,t in edges.items() if e&S=={a})
        remove=[u for u in t if L[u]];add=[u for u in t if not L[u]]
        assert remove and add
        omit.append(dict(skip=a,remove=remove,add=add))
    hidden=queries(batch,mode,L,P,cs,edges,plan)
    counts=dict(feature_bits=len(L),pins=len(P),addresses=len(set(map(address,L))),tables=len(cs),
        groups=len(parts),worlds=prod(len(u)+1 for u in alts),minimal_sets=len(edges),
        sizes=sorted(Counter(map(len,edges)).items()),minimum=len(plan),without_counts=len(set(map(address,free))),
        hidden_if_no_counts=len(hidden))
    print(mode,counts)
    return dict(mode=mode,counts=counts,pins=sorted(P),roles=sorted(L.items()),
        tables=[dict(keys=V,count=k,ids=sorted(ids)) for (V,k),ids in sorted(cs.items())],
        components=[dict(variables=sorted(C),worlds=len(A)+1) for C,A in zip(parts,alts)],
        supports=[dict(addresses=sorted(e),flip=t) for e,t in edges.items()],
        plan=plan,omit=omit,requires_counts_example=hidden[:1])

def main(mode):
    batch=Batch();plans=[panel(p,batch) for p in ['paired','extra_pin']]
    def put(n,b):
        if mode=='stage':
            with open(n,'xb') as f:f.write(b)
        else:assert Path(n).read_bytes()==b,n
    program=batch.data.encode();put('jointpanel.smt2',program)
    put('jointpanel.json',wire(plans)+b'\n')
    expected=''.join(r['expect']+'\n' for r in batch.db.values()).encode()
    uses=sum(len(r['users']) for r in batch.db.values())
    print('formula sha',H(program),'uses',uses,'distinct',len(batch.db),'expected',Counter(expected.splitlines()))
    if mode!='stage':assert Path('jointpanel.out').read_bytes()==expected
    put('jointpanel.cache',wire(dict(stream=H(program),predicted=H(expected),queries=list(batch.db.items())))+b'\n')

if __name__=='__main__':
    assert sys.argv[1:] in (['stage'],['check']);main(sys.argv[1])
