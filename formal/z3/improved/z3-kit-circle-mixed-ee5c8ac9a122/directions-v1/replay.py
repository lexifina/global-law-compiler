"""Closed-form predictions and packed replay."""
import runpy, json, hashlib, collections
from pathlib import Path as P
assert __debug__
p=P('../../tools/plain_circle_a1.py');assert hashlib.sha256(p.read_bytes()).hexdigest()=='62b36289b8c456a5a320377acb13c2630f687a87cac0a5c996e90ba1e01c99d6'
prog=runpy.run_path(str(p));F=json.loads(P('forms.json').read_bytes());freq=collections.Counter(r['form'] for r in map(json.loads,P('rows.jsonl').read_bytes().splitlines()))
assert set(freq)==set(F) and sum(freq.values())==399
stats=collections.Counter()
for k,a in F.items():
    base=a['base'];yes='yes0_0';no='no0_0';flips={f for f in base if f.startswith('flip')}
    tail=flips-{'flip0'}
    assert not tail or tail=={'flip1'} and not base['flip1']
    for guard,x in [(yes,1),(no,0)]:
        if guard in a['pair']:assert base[guard+'_from']==base[guard+'_to']==x
    guard_set=set(a['pair']);assert guard_set in ({yes},{no},{yes,no})
    def packed(v):
        # Clip the intervals onto the fixed permitted domain first.
        def span(g):
            if g not in guard_set:return []
            lo,hi=v[g+'_from'],v[g+'_to'];assert lo<=hi
            return [[max(lo,0),min(hi,1)]] if lo<=1 and hi>=0 else []
        ops=[prog['compile_step'](dict(yes=span(yes),no=span(no),otherwise='invert' if v['flip0'] else 'copy'))]
        if tail:ops.append((0,0,3*int(v['flip1'])))
        return list(map(list,prog['compute'](tuple(ops))))
    table=packed(base);assert table==a['table']
    def test(d,points,target):
        new=packed(base|d);assert new==points
        diff=new!=table if target=='table' else (any(len(row)!=1 for row in new)!=a['hit'])
        assert diff
    if len(guard_set)==1:
        gap={yes+'_from' if yes in guard_set else no+'_to'}
        H=[gap];T=[flips|gap]
    else:
        H=[{yes+y,no+n} for y in ('_from','_to') for n in ('_from','_to')]
        T=[{yes+'_from',no+n}|tail for n in ('_from','_to')]
    for target,prediction in [('table',T),('hit',H)]:
        cores=a[target+'_cores']
        assert len(cores)==len(prediction) and all(set(c['locks']) in prediction for c in cores)
        assert all(any(set(c['locks'])==z for c in cores) for z in prediction)
        mandatory=set.intersection(*prediction)
        assert mandatory=={s for s,examples in a['free'].items() if target in examples}
        for c in cores:
            assert set(c['deletions'])==set(c['locks'])
            for slot,w in c['deletions'].items():
                assert set(c['locks'])&set(w['set'])=={slot}
                test(w['set'],w['points'],target);stats[target+'_deletions']+=freq[k]
        for mode in ('free','pair'):
            for slot,results in a[mode].items():
                if target not in results:continue
                w=results[target];assert set(w['set'])<=({slot} if mode=='free' else {slot+'_from',slot+'_to'})
                test(w['set'],w['points'],target);stats[mode+'_'+target]+=freq[k]
    for label,w in a['erased'].items():
        t=packed(w['set']);assert t==w['points'] and all(len(row)==1 for row in t)==(label=='all_unique')
        stats['erased']+=freq[k]
print(dict(sorted(stats.items())))
