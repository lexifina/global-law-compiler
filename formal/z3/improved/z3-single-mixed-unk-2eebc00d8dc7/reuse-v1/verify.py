"""Check equivalence witnesses, not search hashes."""
import sys,os,json,gzip,itertools,collections
from pathlib import Path as P
if not __debug__:raise RuntimeError('assertions required')
base=P.cwd();repair=P('../../../../repair').resolve();sys.path.insert(0,str(repair))
os.chdir(repair);import direct6 as d;os.chdir(base)
S={s['id']:s for s in map(json.loads,gzip.open('../sources.jsonl.gz'))}
R={s['id']:s for s in map(json.loads,open('matches.jsonl'))}
assert list(R)==list(S)==json.load(open('../ids.json'))
T={i:[d.parse(s['family'],a['smt'],'') for a in json.loads(s['evidence'])['attacks']] for i,s in S.items()}
# Apply the proposed renaming on the left. Compare unordered children as bags.
def bag(t,r):
    if type(t)==str:return ('symbol',r[t])
    if type(t)!=tuple:return (type(t).__name__,str(t))
    op,*args=t;v=tuple(bag(x,r) for x in args)
    if op in ('+','*','or','and','distinct','=','atleast2'):v=frozenset(collections.Counter(v).items())
    return op,v

def witness(i,j):
    assert R[i]['mode']==R[j]['mode'] and R[i]['signal']==R[j]['signal']
    for (t,D),(u,E),x,y in zip(T[i],T[j],R[i]['names'],R[j]['names'],strict=True):
        assert sorted(x)==sorted(D) and sorted(y)==sorted(E)
        m=dict(zip(x,y,strict=True));assert all(D[z]==E[w] for z,w in m.items())
        assert bag(t,m)==bag(u,{k:k for k in E})

counts=collections.Counter();extra=[]
for i,j in itertools.combinations(R,2):
    for k in ('text','alpha','schema'):
        b=j in R[i][k+'_peers'];assert b==(i in R[j][k+'_peers'])==(R[i]['keys'][k]==R[j]['keys'][k])
        counts[k]+=b
    assert (j in R[i]['text_peers'])==(S[i]['statement']==S[j]['statement'])
    if j in R[i]['alpha_peers']:
        witness(i,j)
        if j not in R[i]['text_peers']:extra.append([i,j])
assert counts=={'text':43,'alpha':47,'schema':961} and len(extra)==4
# Deliberately false joins with the same decision and numeric-hole skeleton.
rejected=0
for i,j in itertools.combinations(R,2):
    if j in R[i]['schema_peers'] and j not in R[i]['alpha_peers'] and R[i]['signal']==R[j]['signal']:
        try:witness(i,j)
        except AssertionError:rejected+=1
        else:raise AssertionError((i,j))
assert rejected>0
print('unordered pairs',len(R)*(len(R)-1)//2,counts,'extra',extra,'rejected same-signal template joins',rejected)
