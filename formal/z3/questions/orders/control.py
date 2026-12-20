"""One fixed reading and case only. Attacks indexed by target: g[v] are those
that defeat v. Already active and in force; no implied transitive closure.
Do not use assertions to validate an answer. Public entry: settle.
"""
from collections import deque
from itertools import product

class Defer(Exception):pass

def check(b,message='inconsistent packet'):
    if not b:raise Defer(message)

def validate(g):
    check(type(g)==list and 1<=len(g)<=300000,'missing/oversized graph')
    check(all(type(row)==list for row in g) and sum(map(len,g))<=600000,'malformed/oversized links')
    check(all(all(type(u)==int and 0<=u<len(g) for u in row) and len(set(row))==len(row) for row in g),'invalid link')

def peel(g):
    # attacker counts are decremented only when a loser is processed
    degree=list(map(len,g)); out=[[] for _ in g];todo=deque()
    live=[None]*len(g); rank=[0]*len(g)
    for v,parents in enumerate(g):
        if not parents:live[v]=True;todo.append(v)
        for u in parents:out[u].append(v)
    while todo:
        u=todo.popleft()
        for v in out[u]:
            if live[v] is not None:continue
            degree[v]-=1
            if live[u] or not degree[v]:
                rank[v]=rank[u]+1;live[v]=not live[u];todo.append(v)
    return live,rank

def proof(g,x,r):
    # Reason.lean matches the fully decided packet; partial replay leaves
    # residual to a second unrestricted procedure (do not assume these bits).
    if len(x)!=len(g) or len(r)!=len(g) or any(type(n)!=int or n<0 for n in r):return False
    for v,b in enumerate(x):
        if b is None:continue
        if b is True:
            if any(x[u] is not False or r[u]>=r[v] for u in g[v]):return False
        elif b is False:
            if not any(x[u] is True and r[u]<r[v] for u in g[v]):return False
        else:return False
    return True

def step(g,x):return [not any(x[u] for u in row) for row in g]

def split(g,x):
    # Search at most two distinct solutions, preserving boundaries between
    # adjacent strong components. Combine independent WEAK components with
    # zero absorbing, not by first non-unique result.
    import networkx as nx
    H=nx.DiGraph();H.add_nodes_from(i for i,a in enumerate(x) if a is None)
    check(len(H)<=4096 and sum(map(len,g))<=30000 and len(g)<=20000,'residual caps')
    H.add_edges_from((u,v) for v in list(H) for u in g[v] if u in H)
    K=nx.condensation(H); trials=50000; y=x.copy(); ways=1
    for weak in nx.weakly_connected_components(K):
        layers=[sorted(K.nodes[i]['members']) for i in nx.topological_sort(K.subgraph(weak))]
        check(len(layers)<=300 and max(map(len,layers))<=14,'large component')
        def walk(j):
            nonlocal trials
            if j==len(layers):
                yield dict((v,y[v]) for i in layers for v in i); return
            nodes=layers[j]
            for bits in product((False,True),repeat=len(nodes)):
                trials-=1;check(trials>=0,'assignment cap')
                for v,b in zip(nodes,bits):y[v]=b
                if all(y[v]!=any(y[u] for u in g[v]) for v in nodes):yield from walk(j+1)
        it=walk(0);a=next(it,None)
        if a is None:return 0,None
        if next(it,None) is not None:ways=2
        it.close()
        for v,b in a.items():y[v]=b
    check(step(g,y)==y)
    return ways,y if ways==1 else None

def clause(g):
    from pysat.solvers import Cadical195
    check(len(g)<=20000 and sum(map(len,g))<=30000,'replay cap')
    with Cadical195() as sat:
        for v,row in enumerate(g,1):
            sat.add_clause([v]+[u+1 for u in row])
            for u in row:sat.add_clause([-v,-(u+1)])
        def ask():
            sat.conf_budget(50000);res=sat.solve_limited()
            check(res is not None,'SAT budget')
            if not res:return None
            m=set(sat.get_model());x=[i+1 in m for i in range(len(g))]
            check(step(g,x)==x);return x
        a=ask()
        if a is None:return 0,None
        sat.add_clause([(-v if b else v) for v,b in enumerate(a,1)])
        return (2,None) if ask()!=None else (1,a)

def settle(g,mode):
    try:
        validate(g)
        check(mode in ('all','winners','either'),'name admissible convention(s)')
        a=[not row for row in g]
        if mode=='all':
            check(a==step(g,[True]*len(g)))
            return 'all',1,a
        direct=all(not row or any(not g[u] for u in row) for row in g)
        if direct:
            check(a==step(g,a))
            return 'direct',1,a
        check(mode=='winners','answers depend on reinstatement')
        x,r=peel(g);check(proof(g,x,r))
        if None not in x:
            check(x==step(g,x))
            return 'rank',1,x
        count,answer=split(g,x);check((count,answer)==clause(g))
        return 'split',count,answer
    except Defer as e:return 'unknown: '+str(e),None,None
