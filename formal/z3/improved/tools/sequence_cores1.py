"""proofimp-z3-20261217-1140
Exhaustive finite premise selection, not enumeration of integer values. Two encodings.
"""
from functools import lru_cache
from itertools import combinations
from hashlib import sha256
import re
assert __debug__

@lru_cache(None)
def domain(m):
    # Truth table represented by bits, bit k selects precisely the premises in k.
    assert 3<=m<=18
    full=(1<<(1<<m))-1
    return full,tuple((full//((1<<(1<<j))+1))<<(1<<j) for j in range(m))

def mask(indices):return sum(1<<j for j in indices)

def conflict_sets(f,v,s,mode):
    n=len(v);row=mode=='row';out=[]
    def add(indices):out.append(sorted(set(indices)))
    if f=='distinct':
        for j,k in combinations(range(n),2):
            if v[j]==v[k]:add([j,k]+([n] if row else []))
    elif row:
        for j,t in enumerate(v):
            if t!=s+j:add([j,n])
    else:
        # Unit links survive exactly at the selected step slots. Each mismatched pair
        # of fixed ends connected by a whole path conflicts. Origin is a virtual end.
        for k,t in enumerate(v):
            if t!=s+k:add([k,*range(n,n+k+1)])
            for j in range(k):
                if t-v[j]!=k-j:add([j,k,*range(n+j+1,n+k+1)])
    return sorted(out,key=lambda c:(len(c),c))

def enumerate_bad(f,v,s,mode,full,bits):
    # Independent sweep. Distinct: remember which values are occupied. Next:
    # subtract the position; an active unit edge now requires equal offsets.
    n=len(v);row=mode=='row';bad=0;state={}
    if f=='distinct':
        for j,t in enumerate(v):
            prev=state.get(t,0);bad|=bits[j]&prev;state[t]=bits[j]|prev
        return bad&bits[n] if row else bad
    state[s]=bits[n]
    for j,t in enumerate(v):
        offset=t-j
        if j:
            link=bits[n] if row else bits[n+j]
            for a in state:state[a]&=link
        for a,live in state.items():
            if offset!=a:bad|=live&bits[j]
        state[offset]=bits[j]|state.get(offset,0)
    return bad

def concrete(f,v,s,mode,selected):
    # Check satisfiability by actually constructing a completion or identifying
    # a forced clash. Only selected pins bind; unselected differences are free.
    n=len(v);J=set(selected);w=[t if j in J else None for j,t in enumerate(v)]
    if mode=='row' and n not in J:return [0 if x is None else x for x in w]
    if f=='distinct':
        high=max(v)+1;w=[high+j if x is None else x for j,x in enumerate(w)]
        return w if len(set(w))==n else None
    if n in J:
        if w[0] not in (None,s):return None
        w[0]=s
    cuts=[0]+[j for j in range(1,n) if mode!='row' and n+j not in J]+[n]
    for lo,hi in zip(cuts,cuts[1:]):
        a=next((j for j in range(lo,hi) if w[j] is not None),None)
        val=0 if a is None else w[a]+lo-a
        for j in range(lo,hi):
            if w[j] not in (None,val):return None
            w[j]=val;val+=1
    return w

def parse(strings,prefix,m):
    assert all(re.fullmatch(prefix+r'(0|[1-9][0-9]*)',x) for x in strings)
    c=sorted(int(x[len(prefix):]) for x in strings)
    assert len(set(c))==len(c) and all(0<=j<m for j in c)
    return c

@lru_cache(None)
def catalog(f,v,s,mode):
    n=len(v);assert 3<=n<=9 and f in ['next','distinct'] and mode in ['row','slot']
    m=n+1 if mode=='row' else 2*n if f=='next' else n
    full,bits=domain(m);bad=enumerate_bad(f,v,s,mode,full,bits)
    mus=conflict_sets(f,v,s,mode);up=0
    for c in mus:
        hit=full
        for j in c:hit&=bits[j]
        up|=hit
        assert concrete(f,v,s,mode,c) is None
        assert all(concrete(f,v,s,mode,set(c)-{j}) is not None for j in c)
    assert up==bad and len({tuple(c) for c in mus})==len(mus)
    return m,bad,mus,sha256(bad.to_bytes((1<<m)//8,'little')).hexdigest()

def review(f,v,s,mode,reported,drops,q):
    v=tuple(v);m,bad,mus,h=catalog(f,v,s,mode)
    core=parse(reported,'row' if mode=='row' else 'bound',m)
    assert (not core)==(q=='sat')==(not mus)
    top=(1<<m)-1
    assert drops==['unsat' if (bad>>(top^(1<<j)))&1 else 'sat' for j in range(m)]
    assert not bad&1 and bool(bad>>top)==(q=='unsat')
    # Check every subset of the *reported* core by a third method with a concrete witness.
    for size in range(len(core)+1):
        for sub in combinations(core,size):
            witness=concrete(f,v,s,mode,sub)
            assert (witness is None)==bool((bad>>mask(sub))&1)
            if witness is not None:
                assert all(witness[j]==v[j] for j in sub if j<len(v))
    inside=[c for c in mus if set(c)<=set(core)]
    assert bool(inside)==bool(core)
    repairs=[]
    if core:
        for j in inside[0]:
            fixes=set(inside[0])-{j};w=concrete(f,v,s,mode,fixes);assert w is not None
            repairs.append([j,w])
    return dict(mode=mode,reported=core,minimal=core in mus if core else None,minimal_inside=inside,
                all_minimal=mus,relax_inside=repairs,masks=1<<m,unsat=bad.bit_count(),table=h,
                core_subsets=1<<len(core) if core else 0)
