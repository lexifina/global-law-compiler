"""Independent path/cut and packing verifier."""
from itertools import product,permutations
from collections import defaultdict

def closure(n,es,omit=-1):
    # Column j bit i marks that i forces j. Forward propagate *all* origins.
    A=[[] for _ in range(n)]; R=[1<<v for v in range(n)]
    for k,(i,j) in enumerate(es):
        if k!=omit:A[i].append(j)
    pending=set(range(n))
    while pending:
        i=pending.pop()
        for j in A[i]:
            gain=R[i]&~R[j]
            if gain:R[j]|=gain;pending.add(j)
    return R

def bits(z):
    while z:
        b=z&-z; yield b.bit_length()-1; z-=b

def sensitivity(n,es,tree,queries,pack):
    tested={}; possible=set()
    if tree:
        assert sorted(v for u,v in es)==list(range(1,n)) and all(u<v for u,v in es)
        up={v:(u,k) for k,(u,v) in enumerate(es)}
        counts=[0]*n
        for i in range(1,n):
            u,k=up[i];counts[i]=counts[u]+(k in pack)
        # No directed path can contain two packed edges.
        assert max(counts)<=1
        for s,target in queries:
            t=target
            h=set()
            while t!=s and t:t,k=up[t];h.add(k)
            tested[s,target]=h if t==s else None
        return tested,set(range(len(es)))
    base=closure(n,es);changed=defaultdict(set)
    for k in range(len(es)):
        R=closure(n,es,k)
        for t,z in enumerate(R):
            assert z|base[t]==base[t]
            for s in bits(z^base[t]):
                changed[s,t].add(k); possible.add(k)
    assert all(len(E&pack)<=1 for E in changed.values())
    for s,t in queries:tested[s,t]=changed[s,t] if base[t]>>s&1 else None
    return tested,possible

def certify(n,es,tree,r,v,b,add,pack):
    p=set(pack);assert len(p)==len(pack)==len(add)==len(set(add)) and p<=b
    d,possible=sensitivity(n,es,tree,list(r)+add,p)
    assert possible==v|b and not v&b and set().union(*(d[q] or set() for q in r))==v
    assert possible==v.union(*(d[q] for q in add))
    for (s,t),(path,e,cut) in r.items():
        assert set(e)==(d[s,t] or set())
        if path is None:
            C=set(cut);assert s in C and t not in C and d[s,t] is None
            assert all(i not in C or j in C for i,j in es)
        else:
            assert cut is None and d[s,t]!=None and set(e)<=set(path)
            u=s
            for k in path:
                i,j=es[k];assert u==i;u=j
            assert u==t
    return [sorted(d[q]&b) for q in add]

def small():
    """All loop-free three-node graphs, including empty, disconnected and cycles."""
    import joins_deck1 as J,reach_panel1 as M
    E=list(permutations(range(3),2));V=list(product(range(3),repeat=2));count=0
    for mask in range(64):
        on=tuple(bool(mask>>i&1) for i in range(6));es=[e for a,e in zip(on,E) if a]
        r,v,b,x=M.profile(3,es,V,False);assert not b
        certify(3,es,False,r,v,b,[],[])
        for s,t in V:
            ys=[h for h in product((False,True),repeat=3) if h[s] and not h[t] and all(not h[i] or h[j] for i,j in es)]
            expected=not ys;found=r[s,t][0]!=None
            ref=J.calc((s,t,*sum(E,())),on)[1]
            assert expected==found==ref;count+=1
    return count
