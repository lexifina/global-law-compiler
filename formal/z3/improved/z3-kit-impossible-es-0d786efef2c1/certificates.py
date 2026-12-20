"""ES: plain dual witnesses, independent of slot generation and SMT.
Use all pairs from source projections. No assumption about candidate probe days.
"""
import gzip,itertools,json,datetime
from collections import defaultdict
assert __debug__
rows=json.load(gzip.open('sources.json.gz'))['rows']
results=json.load(open('days.json'))['panels']
assert set(results)=={f'{s}:{k}' for s in ['digest','unit','all'] for k in [1,2]}
def day(t):return datetime.date.fromordinal(t).isoformat()
for s in ['digest','unit','all']:
    buckets=defaultdict(set)
    for r in rows:
        doc=r['second']
        if not doc:continue
        e=r['rules']['rows'][1][1]
        buckets[dict(digest=doc['sha'],unit=r['unit'],all=0)[s]].add(e)
    pairs=sorted({p for g in buckets.values() for p in itertools.combinations(sorted(g),2)})
    # Select disjoint separators, latest left endpoint first. Each consumes at
    # least k distinct probes. Any such packing suffices if the sizes match.
    disjoint=[]
    for a,b in reversed(pairs):
        if not disjoint or b<=disjoint[-1][0]:disjoint.append((a,b))
    for k in [1,2]:
        v=results[f'{s}:{k}'];T=tuple(v['panel'])
        assert v['distinct_pairs']==len(pairs)
        assert len(set(T))==len(T)==k*len(disjoint)==v['minimum']
        assert list(map(day,T))==v['dates']
        def trace(end,erased):return tuple(0<=d<=end for d in T if d!=erased)
        for erased in (None,)+ (T if k==2 else ()):
            assert all(len({trace(e,erased) for e in g})==len(g) for g in buckets.values())
        assert {c['omit'] for c in v['critical']}==set(T)
        for c in v['critical']:
            d,e=c['confuse'];dropped={c['omit'],*c['erase']}
            assert (d,e) in pairs and dropped<=set(T) and len(dropped)==k
            assert all((t<=d)==(t<=e) for t in set(T)-dropped)
    print(s,len(pairs),'pairs; disjoint required day ranges (inclusive):',*(day(a+1)+'..'+day(b) for a,b in reversed(disjoint)),sep='\t')
