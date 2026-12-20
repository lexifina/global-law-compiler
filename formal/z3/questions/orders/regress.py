from control import *
import clingo, resource, json, random, time

def default(g):
    # Compare using pure negative body programs, not a priority system
    # built into a solver. No projection or minimisation.
    ctl=clingo.Control(['--models=2','--warn=none'])
    ctl.add('base',[],''.join(f'r({i})'+(':-'+','.join(f'not r({j})' for j in row) if row else '')+'.\n' for i,row in enumerate(g)))
    ctl.ground([('base',[])])
    with ctl.solve(yield_=True) as s:
        out=[]
        for m in s:
            a={x.arguments[0].number for x in m.symbols(atoms=True)}
            out.append([v in a for v in range(len(g))])
        assert not s.get().unknown
        return len(out),out[0] if len(out)==1 else None

def exact(g):
    n=len(g)
    answers=[]
    for m in range(1<<n):
        if all((m>>v)&1 == (not any(m>>u&1 for u in row)) for v,row in enumerate(g)):
            answers.append([bool(m>>i&1) for i in range(n)])
            if len(answers)==2:break
    return len(answers),answers[0] if len(answers)==1 else None

def small():
    for n in range(1,4):
        for m in range(1<<(n*n)):
            yield [[u for u in range(n) if m>>(v*n+u)&1] for v in range(n)]
    R=random.Random(67433)
    for n in range(4,13):
        for _ in range(100):
            p=R.random()*.8
            yield [[u for u in range(n) if R.random()<p] for _ in range(n)]

def regression():
    from collections import Counter
    start=time.process_time();cases=Counter()
    for g in small():
        q=settle(g,'winners');a=settle(g,'all');b=settle(g,'either');p=exact(g)
        assert q[1:]==p==default(g)==clause(g),(g,q,p)
        assert a[2]==[not row for row in g] and a[1]==1
        assert (b[1:] if b[1] else None)==(p if p==a[1:] else None)
        cases[q[0]+str(q[1])]+=1
    bad=[[],None,3,[0],[[True]],[[0,0]],[[1]],[[-1]],[[0.0]],['']]
    for g in bad:assert settle(g,'all')[1] is None
    assert settle([[]],'higher')[1] is None
    g=[[],[0],[1]];q=settle(g,'winners')
    assert q[2]==[True,False,True] and settle(g,'all')[2]==[True,False,False] and settle(g,'either')[1] is None
    assert not proof(g,q[2],[0,1,1]) and not proof(g,[True,False,False],[0,1,2])
    # First mutual pair admits two solutions, but the loser choice is
    # constrained by the node downstream. Add a disjoint empty component.
    assert settle([[1],[0],[2,0]],'winners')[2]==[True,False,False]
    assert settle([[1],[0],[2]],'winners')[1]==0
    assert settle([[0,1],[0]],'winners')[2]==[False,True]
    print(json.dumps(dict(invalid=len(bad)+1,cases=cases,sec=time.process_time()-start)))

def families(n):
    yield 'chain',[[]]+[[i-1] for i in range(1,n)]
    yield 'direct',[[]]+[[0] for i in range(1,n)]
    yield 'restored',[[],[0]]+[[1,i-1] if i>2 else [1] for i in range(2,n)]
    yield 'forced-cycle',[[],[0,1]]+[[i-1] for i in range(2,n)]
    if n<=8192:
        yield 'cycle',[[(i+1)%n] for i in range(n)]
        yield 'pairs',[[i^1] for i in range(n)]
        yield 'coupled',[[i^1] if i<2 or i%2 else [i^1,i-2] for i in range(n)]
        yield 'pairs-empty',[[i^1] for i in range(n-2)]+[[n-2],[n-1]]
        yield 'only-one',[[i^1] if i%2 else [i,i^1] for i in range(n)]

def scale():
    for n in [8,16,128,1024,4096,8192,262144]:
        for name,g in families(n):
            s=time.process_time();m,c,x=settle(g,'winners');r=time.process_time()-s
            a=b=None
            if n<=4096:
                s=time.process_time();k=clause(g);a=time.process_time()-s
                s=time.process_time();j=default(g);b=time.process_time()-s
                assert k==j and (c is None or k==(c,x))
            else:k=(None,None)
            print(json.dumps(dict(n=n,shape=name,route=m,count=c,sec=r,actual=k[0],sat=a,asp=b,peak=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)),flush=True)

if __name__=='__main__':regression();scale()
