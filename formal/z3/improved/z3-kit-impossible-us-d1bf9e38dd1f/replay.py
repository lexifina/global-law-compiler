"""US group: corroborate or fail closed. No law bytes."""
from collections import Counter,defaultdict
import sys,json,gzip,re
from pathlib import Path
from itertools import combinations
from hashlib import sha256
from math import prod
import pyarrow as pa,pyarrow.parquet as pq
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
pa.set_cpu_count(1);pa.set_io_thread_count(1)
def emit(file,out):
    b=''.join(json.dumps(t,sort_keys=True)+'\n' for t in out).encode()
    if sys.argv[1]=='stage':
        with open(file,'xb') as f:f.write(b)
    else:assert Path(file).read_bytes()==b

def members(U,k):
    return [dict.fromkeys(U,False)|dict.fromkeys(A,True) for A in combinations(sorted(U),k)]

def join(A,B):
    return [a|b for a in A for b in B if all(a[x]==b[x] for x in a.keys()&b.keys())]

def worlds(r):
    # Generate all k-subsets of each whole table before joining on common features.
    # Join only blocks touching the new table. Filter on original and twin pins.
    L={tuple(t):b for t,b in r['roles']};P={tuple(t):L[tuple(t)] for t in r['pins']}
    parts=[]
    for t in r['tables']:
        U=set(map(tuple,t['keys']));T=join(members(U,t['count']),[{i:P[i] for i in U&P.keys()}]);keep=[]
        for V,S in parts:
            if U&V:T=join(T,S);U|=V
            else:keep.append((V,S))
        parts=keep+[(U,T)]
    assert set.union(*(U for U,T in parts))==set(L)
    assert prod(len(t) for u,t in parts)==r['counts']['worlds']
    def project(f):return frozenset(u[:3]+u[-1:] for u in f)
    edges={project(i for i,b in t.items() if L[i]!=b) for U,T in parts for t in T}
    edges.remove(frozenset());E={e for e in edges if not any(u<e for u in edges)}
    assert E=={frozenset(map(tuple,e['addresses'])) for e in r['supports']}
    plan=set(map(tuple,r['plan']));assert all(plan&e for e in edges)
    for s in r['omit']:
        flip=set(map(tuple,s['remove']+s['add'])); assert plan&project(flip)=={tuple(s['skip'])}
        assert all(L[tuple(i)] for i in s['remove']) and not any(L[tuple(i)] for i in s['add'])
        for U,T in parts:assert {i:L[i]^(i in flip) for i in U} in T
    return plan,E

def packing(r):
    # Lower bound independent of optimization: disjoint two-key changes,
    # each of which must be inspected at least once. Don't assume this is tight.
    S,E=worlds(r);targets=defaultdict(set);match={}
    for e in E:
        if len(e)==2 and len(e&S)==1:
            a,=e&S;b,=e-S;targets[a].add(b)
    def extend(a,seen):
        for b in sorted(targets[a]-seen):
            if b in seen:continue
            seen.add(b)
            if b not in match or extend(match[b],seen):match[b]=a;return True
    for a in sorted(S):assert extend(a,set())
    assert set(match.values())==S and S.isdisjoint(match) and len(match)==len(S)==r['counts']['minimum']
    pairs=sorted([a,b] for b,a in match.items());assert all(frozenset(p) in E for p in pairs)
    # If we inspect everything but a minimal triple, every pair test appears
    # covered. Still an alternative, and all cardinalities remain unchanged.
    e=min((sorted(t) for t in E if len(t)==3));assert all(not t<=set(e) for t in E if len(t)==2)
    print(r['mode'],'joined supports',len(E),'disjoint faults',len(S),'missed by pairs',[a[-1] for a in e])
    return dict(mode=r['mode'],lower_bound_pairs=pairs,uninspected=e)

def unpack(s):
    m=re.fullmatch(r'Literal joint endpoints at characters (\d+):(\d+); require x at least (\d+) and at most (\d+), one subject and origin\. Nonnegative; above (\d+) fails cap\. No other tests or alternatives\. If inverted, fractions cannot help\.',s)
    assert m
    i,j,a,b,h=map(int,m.groups());assert i<j and 0<a<b and b+1==h
    return a,b,h

def probe(q):
    # Known profile: one strict lower endpoint keeps both worked points and the
    # global answer, but fails the literal 'at least' boundary. No new rule.
    s=q['scope'];a,b,h=unpack(s)
    assert q['domain']==[0,h] and q['rules']['rows']==[[a,h],[0,b]] and q['second'] is None
    good=s.replace(f'least {a} ',f'least 0{a} ');bad=s.replace(f'least {a} ',f'least {a+1} ')
    assert unpack(good)==(a,b,h) and unpack(bad)==(a+1,b,h)
    def obs(x):return [(x<=d['x']<=b) for d in q['decided']]
    assert obs(a)==obs(a+1)==[not d['hit'] for d in q['decided']]
    assert a<=a<=b and not a+1<=a<=b and a+1<=b
    return dict(good=good,bad=bad,lost_tick=a,still_works=b)

src=json.load(gzip.open('sources.json.gz'))['rows'];ids=[z['id'] for z in src]
data=pq.read_table('../../../register/audit.parquet',filters=[('id','in',ids)],columns=['id','evidence'],use_threads=False).to_pylist()
Q={r['id']:json.loads(r['evidence'])['record']['question'] for r in data}; assert len(Q)==len(ids)
H={i:sha256(json.dumps(Q[i],sort_keys=True,separators=(',',':')).encode()).hexdigest() for i in ids}
rows=[]
for i in ids:
    peers=[j for j in ids if j!=i and H[i]==H[j]];assert all(Q[i]==Q[j] for j in peers)
    rows.append(dict(id=i,question_sha=H[i],other_exact_metadata=peers,scope_test=None if Q[i]['unit']=='table row' else probe(Q[i])))
print('distinct questions',len(set(H.values())),'peers',Counter(len(t['other_exact_metadata']) for t in rows),'floor tests',sum(bool(r['scope_test']) for r in rows))
emit('metadata.jsonl',rows);emit('packing.jsonl',map(packing,json.load(open('jointpanel.json'))))
