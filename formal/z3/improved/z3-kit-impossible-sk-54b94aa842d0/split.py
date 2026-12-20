"""SK metadata regression. No legal claims."""
import json,itertools,sys
sys.path.insert(0,'../tools')
from address_joint1 import frames
assert __debug__
for m in ('paired','extra_pin'):
    try: frames(m)
    except ValueError as e: assert str(e)=='unstable role within namespace'
    else: raise AssertionError('a broader address key merged inconsistent labels')
P,=json.load(open('scope.json'));T=P['tables'];assert len(T)==8 and sum(len(t['ids']) for t in T)==24
tr=P['trials'][1];assert tr['mode']=='paired' and tr['hist'][0]==[4,20]
cores=tr['cores'];pairs=[s for s in cores if len(s)==2];assert len(pairs)==13
assert [s for s in cores if len(s)!=2]==[[0,2,4]]
D={t['group']:t for t in map(json.loads,open('addresses.jsonl'))}
for indices,Y in tr['models']:
    M=set(map(tuple,Y))
    for i in indices:
        for r in D[T[i]['group']]['rows']:
            A=r['order'];F=r['feature'];k=r['k']
            assert sum((F,a) in M for a in A)==k
            assert all(((F,a) in M)==(a in A[:k]) for a in [r['original'],r['twin']])
# Distinct partitions modulo color names. Check all assignments with <=4 colors.
def color(cs):
    for Z in itertools.product(range(4),repeat=len(T)):
        if list(dict.fromkeys(Z))!=list(range(max(Z)+1)):continue
        if all(len({Z[j] for j in c})>1 for c in cs):yield Z
exact=set(color(cores));naive=set(color(pairs));assert exact<naive
assert all(len(set(z))==4 for z in naive) and (len(exact),len(naive))==(20,24)
assert all(z[0]==z[2]==z[4] for z in naive-exact)
print('SK: paired model witnesses replayed; 4 of 24 pair-only minimum plans invalid, e.g.',min(naive-exact))
