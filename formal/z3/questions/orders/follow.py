"""Conditional query: do all, some, or no admissible choices leave
opposite effects? No choices is a separate result, not an all.
For one event, fixed set of active rules and priority links only.
"""
from control import *
import clingo

def programs(g,sign):
    # Ask for at most 1 model per class by constraining independent bits.
    ctl=[];results=[]
    defs=[f'w({i})'+(':-'+','.join(f'not w({j})' for j in row) if row else '')+'.\n' for i,row in enumerate(g)]
    checks=[f's({int(v)}):-w({i}).\n' for i,v in enumerate(sign)]
    for constrain in (':-s(1),s(0).',':-not s(1). :-not s(0).'):
        c=clingo.Control(['--models=1','--warn=none','--solve-limit=50000,umax'])
        c.add('base',[],''.join(defs+checks)+constrain);c.ground([('base',[])])
        result=c.solve();check(not result.unknown,'ASP cap');results.append(result.satisfiable)
    return results

def choices(g,sign):
    # Replay with two selectors: positive and negative supported. Selectors
    # are equivalent to their disjunctions, not just one implication.
    from pysat.solvers import Cadical195
    with Cadical195() as c:
        for v,row in enumerate(g,1):
            for u in row:c.add_clause([-(u+1),-v])
            c.add_clause([v]+[u+1 for u in row])
        a=len(g)+1;b=a+1
        for s,z in enumerate([a,b]):
            yes=[i for i,k in enumerate(sign,1) if k==s]
            c.add_clause([-z]+yes)
            for k in yes:c.add_clause([-k,z])
        def ask(l,mixed):
            c.conf_budget(50000);res=c.solve_limited(assumptions=l)
            check(res is not None,'clause cap')
            if res:
                m=set(c.get_model());x=[i+1 in m for i in range(len(g))]
                check(x==step(g,x) and (len({v for v,k in zip(sign,x) if k})==2)==mixed)
            return res
        return [ask([-a],False) or ask([-b],False),ask([a,b],True)]

def rate(bits):
    no,yes=bits
    return ('some' if no else 'all') if yes else ('none' if no else 'no assignment')

def compare(g,sign,mode):
    try:
        validate(g)
        check(type(sign)==list and len(sign)==len(g) and all(type(z)==bool for z in sign),'effects')
        # Either means compare answers even when the live sets differ.
        check(mode in ('winners','either','all'),'convention')
        if mode=='either':
            m,c=compare(g,sign,'winners');p,k=compare(g,sign,'all')
            check(k==c and c in ('all','none'),'sensitive to reading')
            return 'same/'+m,c
        m,n,x=settle(g,mode)
        if n==1:
            flags=set(v for i,v in enumerate(sign) if x[i]);b=len(flags)==2
            check(b==(any(t and y for t,y in zip(sign,x)) and any(not t and y for t,y in zip(sign,x))))
            return m,rate([not b,b])
        if n==0:return m,'no assignment'
        check(n==2 or m in ('unknown: large component','unknown: residual caps','unknown: assignment cap'),m)
        check(len(g)<=12000 and sum(map(len,g))<=24000,'fallback caps')
        a=choices(g,sign);b=programs(g,sign);check(a==b and (n!=2 or any(a)))
        return 'project',rate(a)
    except (Defer,RuntimeError) as e:return 'defer: '+str(e),'unknown'

def dense(scores,sign):
    # The edge convention is all strictly higher scores. No quadratic roster.
    check(type(scores)==type(sign)==list and 1<=len(scores)==len(sign)<=300000)
    check(all(type(n)==int for n in scores) and all(type(v)==bool for v in sign))
    cap=max(scores);both=len(set(v for v,k in zip(sign,scores) if k==cap))==2
    check(both==(max((n for n,b in zip(scores,sign) if b),default=None)==max((n for n,b in zip(scores,sign) if not b),default=None)))
    return 'all' if both else 'none'
