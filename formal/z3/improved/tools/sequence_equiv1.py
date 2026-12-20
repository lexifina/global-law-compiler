"""proofimp-z3-20261217-1140
Integers, >=3 positions. Lift the exact W07 register grammar, not a legal text.
Return the query stream and normalized keys; never accept unknown or partial answers.
"""
import re,hashlib,json,collections
assert __debug__
H=lambda b:hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def app(op,*args):return '('+' '.join((op,*map(str,args)))+')'
def eq(a,b):return app('=',a,b)
def And(*a):return app('and',*a)
def Not(a):return app('not',a)
def names(n):return ['p__'+str(i) for i in range(n)]

def predicates(f,n):
    x=names(n);assert n>=3
    if f=='next':
        steps=[eq(app('-',b,a),1) for a,b in zip(x,x[1:])]
        goal=And(eq(x[0],'s'),*steps)
        plain=And(*(eq(t,app('+','s',j)) for j,t in enumerate(x)))
        return goal,plain,And(*steps)
    assert f=='distinct'
    terms=[1]
    for j in range(1,n):
        prior=[eq(x[j],v) for v in x[:j]]
        seen=prior[0] if j==1 else app('or',*prior)
        terms.append(app('ite',seen,0,1))
    return app('distinct',*x),eq(app('+',*terms),n),And(*(Not(eq(a,b)) for a,b in zip(x,x[1:])))

def lift(row):
    r=row['row'];route=row['route'];raw=r['statement'];text=' '.join(raw.split())
    assert H(raw.encode())==route['statement_sha']
    # Consume the maximal ordered prefix of p__j value pins; leave all other bytes of goal intact.
    assert text.startswith('(and ') and text.endswith(')')
    tail=text[5:-1];v=[]
    while m:=re.match(r'\(= p__'+str(len(v))+r' ([0-9]+)\) ',tail):
        v.append(int(m[1]));tail=tail[m.end():]
    n=len(v);assert n>=3
    if tail.startswith('(distinct '):
        f='distinct';goal=tail;s=None;args=v;b=len(set(v))==n
    else:
        f='next';anchor=re.match(r'\(= p__0 ([0-9]+)\) ',tail);assert anchor
        s=int(anchor[1]);args=[v,s];b=v==list(range(s,s+n))
        goal='(and (= p__0 s) '+tail[anchor.end():]+')'
    assert goal==predicates(f,n)[0] and args==route['args']
    assert 'w07:'+f==r['family']==route['family']==row['quality']['family']
    assert route['query']==('sat' if b else 'unsat')
    return f,n,v,s

def probe(f,n,case):
    if case=='positive':return list(range(n))
    if case=='negative':return [0]*n
    assert case=='mutant'
    if f=='next':return list(range(1,n+1))
    return list(range(n-1))+[0]

def guards(f,v):
    if f=='next':return [j for j,y in enumerate(v) if y!=(v[j-1]+1 if j else 0)]
    return [[j,k] for j in range(len(v)) for k in range(j+1,len(v)) if v[j]==v[k]]

def necessity(f,n):
    # Deleting any one guard changes the unpinned predicate. Replay, no SAT query per concrete vector.
    base=list(range(n));assert not guards(f,base)
    which=range(n) if f=='next' else ([j,k] for j in range(n) for k in range(j+1,n))
    result=[]
    for g in which:
        v=base[:]
        if f=='next':v[g:]=[t+1 for t in base[g:]]
        else:v[g[1]]=v[g[0]]
        assert guards(f,v)==[g]
        result.append({'guard':g,'witness':v})
    return result

def program(rows):
    users=collections.defaultdict(list)
    for r in rows:
        f,n,_,_=lift(r);users[n,f].append(r['id'])
    stream=['(set-logic QF_LIA)'];queries={};proofs=[]
    for n in sorted({n for n,_ in users}):
        x=names(n);decl=[app('declare-const',t,'Int') for t in ['s']+x]
        stream.extend(['(push 1)',*decl])
        def ask(f,case,expr,answer,ids):
            assert '\n' not in expr
            key=H(enc(['QF_LIA',decl,expr])); assert key not in queries
            queries[key]=dict(key=key,n=n,family=f,case=case,predict=answer,users=sorted(ids))
            stream.extend(['(push 1)',app('assert',expr),'(check-sat)','(pop 1)'])
            return key
        both=sorted(f for k,f in users if k==n)
        ask('*','background','true','sat',[i for f in both for i in users[n,f]])
        for f in both:
            ids=users[n,f];goal,plain,weak=predicates(f,n)
            key=ask(f,'disagreement',app('xor',goal,plain),'unsat',ids)
            replay={}
            for case in ('positive','negative','mutant'):
                v=probe(f,n,case);replay[case]=v
                truth=not guards(f,v);assert truth==(case=='positive')
                tests=[goal,plain] if truth else [Not(goal),Not(plain)]
                if case=='mutant':tests.append(weak)
                ask(f,case,And(eq('s',0),*(eq(t,y) for t,y in zip(x,v,strict=True)),*tests),'sat',ids)
            proofs.append(dict(n=n,family=f,key=key,replay=replay,necessity=necessity(f,n),uses=len(ids)))
        stream.append('(pop 1)')
    stream.append('(exit)')
    return ('\n'.join(stream)+'\n').encode(),list(queries.values()),proofs

def check_answers(queries,out):
    assert out==b''.join((q['predict']+'\n').encode() for q in queries)
    return b''.join(enc(dict(key=q['key'],answer=a)) for q,a in zip(queries,out.decode().splitlines(),strict=True))
