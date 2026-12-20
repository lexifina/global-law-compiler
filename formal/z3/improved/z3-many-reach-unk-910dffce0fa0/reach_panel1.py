"""Plain diagnostics on simple digraphs.
All ordered pairs allowed. A test observes only a change in reachability.
"""
from collections import defaultdict

def bfs(adj,s,skip=-1):
    via={s:None}; queue=[s]
    for u in queue:
        for k,v in adj[u]:
            if v not in via and k!=skip:
                via[v]=k;queue.append(v)
    return via

def route(es,tree,t):
    path=[]
    while tree[t]!=None:
        k=tree[t];path.append(k);t=es[k][0]
    return path[::-1]

def profile(n,es,qs,tree):
    # Output r: trace per original pair. pool: extra pairs -> necessary edges.
    assert len(set(es))==len(es) and all(0<=u<n and 0<=v<n for u,v in es+qs)
    adj=[[] for i in range(n)]
    for k,(a,b) in enumerate(es):adj[a].append((k,b))
    r={}; pool={}
    if tree:
        # Rooted arborescence. Maximal paths are sufficient: every
        # nonempty path lies on at least one root-to-leaf path.
        assert len(es)==n-1 and {b for a,b in es}==set(range(1,n))
        root=bfs(adj,0);assert len(root)==n
        for s,t in qs:
            T=bfs(adj,s); p=route(es,T,t) if t in T else None
            r[s,t]=(p,p or [],None if p!=None else sorted(T))
        for t in range(1,n):
            if not adj[t]:pool[0,t]=route(es,root,t)
    else:
        for s in range(n):
            T=bfs(adj,s); needed=defaultdict(list)
            # Any edge outside the tree leaves a complete witness tree.
            for k in sorted(v for v in T.values() if v!=None):
                for t in T.keys()-bfs(adj,s,k).keys():needed[t].append(k)
            for u,t in qs:
                if u==s:r[s,t]=(route(es,T,t) if t in T else None,needed.get(t,[]),None if t in T else sorted(T))
            for t in needed:pool[s,t]=needed[t]
    visible=set().union(*(set(x[1]) for x in r.values()))
    blind=set().union(*pool.values())-visible
    extra={p:frozenset(e)&blind for p,e in pool.items() if blind.intersection(e)}
    return r,visible,blind,extra

def dual(extra):
    # Primal greedy with dual packing witness. Scores alone never prove optimality.
    groups=defaultdict(list)
    for p,e in sorted(extra.items()):groups[e].append(p)
    family=sorted(groups,key=lambda e:(-len(e),sorted(e)))
    incident=defaultdict(set)
    for i,e in enumerate(family):
        for k in e:incident[k].add(i)
    return family,groups,incident

def reduce_panel(extra):
    family,groups,inc=dual(extra)
    # Discard subsumed columns or redundant constraints one at a time.
    todo=set(inc); ids=set(range(len(family))); fixed=[]; packing=[]
    while todo:
        for k in sorted(todo):
            I=inc[k]&ids
            assert I
            if len(I)==1:
                i=min(I);fixed.append(groups[family[i]][0]);packing.append(k)
                todo-=family[i]; ids.remove(i);break
            if any((inc[j]&ids)<=I for j in set.intersection(*(set(family[i]) for i in I))&todo-{k}):
                todo.remove(k);break
        else:
            for i in sorted(ids,reverse=True):
                row=family[i]&todo
                if not row or any(row<=family[j] for j in inc[min(row)]&ids-{i}):
                    ids.remove(i);break
            else:break
    return fixed,packing,{groups[family[i]][0]:family[i]&todo for i in sorted(ids)}

def problem(extra,tree):
    if tree:
        # all root-leaf paths that still have blind edges must be used:
        # a blind ancestor cannot have a visible descendant leaf in this deck.
        return sorted(extra),[max(extra[p]) for p in sorted(extra)],{}
    fixed,pack,h=reduce_panel(extra)
    W=set().union(*h.values())
    N={u:set().union(*(s for s in h.values() if u in s)) for u in W}
    if len(W)>=70:
        from random import Random
        rand=Random(1);best=[]
        for _ in range(6):
            S=set(W);choice=[]
            while S:
                u=min(sorted(S),key=lambda u:len(N[u]&S)+rand.random()*2);choice.append(u);S-=N[u]
            if len(choice)>len(best):best=choice
        return fixed,pack+best,h
    while W:
        u=min(W,key=lambda u:(len(N[u]&W),u));pack.append(u);W-=N[u]
    return fixed,pack,h

def bundle(tasks):
    # Solve only the residual exact-cover-at-packing-bound problems.
    text=[]
    for h,pack in tasks:
        if not h:continue
        text+= ["(set-logic QF_FD)"]
        inc=defaultdict(list)
        for i,row in enumerate(h.values()):
            text.append(f"(declare-const x{i} Bool)")
            for k in row:inc[k].append(f"x{i}")
        for k in sorted(inc):
            literals=" ".join(inc[k]);text.append(f"(assert (or {literals}))")
            if k in pack:text.append(f"(assert ((_ at-most 1) {literals}))")
        for i,row in enumerate(h.values()):
            if not row.intersection(pack):text.append(f"(assert (not x{i}))")
        text.extend(["(check-sat)","(get-value ("+" ".join(f"x{i}" for i in range(len(h)))+"))","(reset)"])
    return "\n".join(text)+"\n"
