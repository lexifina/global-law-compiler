"""Exact completion profiles at a fixed binary axis."""
import csv,hashlib,itertools,json,runpy,sys
from collections import Counter
from pathlib import Path
assert __debug__
H=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
read=lambda p: json.loads(Path(p).read_bytes())
line=lambda p: [json.loads(s) for s in Path(p).read_text().splitlines()]
enc=lambda x: json.dumps(x,sort_keys=True,separators=(',',':'))
assert H('../../tools/plain_circle_a1.py')=='62b36289b8c456a5a320377acb13c2630f687a87cac0a5c996e90ba1e01c99d6'
plain=runpy.run_path('../../tools/plain_circle_a1.py')

def schema(steps):
    values={}; guards={}
    for i,s in enumerate(steps):
        values[f'flip{i}']=int(s['otherwise']=='invert')
        for side in ('no','yes'):
            for j,(a,b) in enumerate(s[side]):
                assert 0<=a<=b<=1
                tag=f'{side}{i}_{j}'
                guards[tag]=(tag+'_from',tag+'_to')
                values[tag+'_from']=a;values[tag+'_to']=b
    return values,guards

def worlds(steps,values,guards,alphabet):
    # All original integer locks are to zero or one. Saturation at -1 and 2
    # preserves every comparison to these two points, including equality to locks.
    for row in itertools.product(*[range(2) if k.startswith('flip') else alphabet for k in values]):
        w=dict(zip(values,row,strict=True))
        if any(w[a]>w[b] for a,b in guards.values()): continue
        ops=[]
        for i,s in enumerate(steps):
            def mask(side):
                intervals=[guards[f'{side}{i}_{j}'] for j in range(len(s[side]))]
                return sum(1<<x for x in (0,1) if any(w[a]<=x<=w[b] for a,b in intervals))
            ops.append((mask('yes'),mask('no'),3*w[f'flip{i}']))
        yield w,plain['compute'](tuple(ops))

def alarm(p):return any(len(t)!=1 for t in p)
def sets(keys):
    for n in range(len(keys)+1):
        for c in itertools.combinations(keys,n):yield frozenset(c)

def profile(steps,typed):
    v,g=schema(steps); cases=list(worlds(steps,v,g,range(2) if typed else range(-1,3)))
    orig,=[p for w,p in cases if w==v]
    # Use actual changed coordinates; no assumption that fields can vary independently.
    # Start with exact change support, then subset-union to include unchanged releases.
    changes={}; supports=list(sets(v))
    for w,p in cases:
        changed=frozenset(k for k in v if w[k]!=v[k])
        changes.setdefault(changed,{}).setdefault(p,{k:w[k] for k in sorted(changed)})
    anyfree={s:dict(changes.get(s,{})) for s in supports}
    for k in v:
        for s in supports:
            if k in s:
                for p,d in anyfree[s-{k}].items():anyfree[s].setdefault(p,d)
    # Check all subsets: direct agreement on unreleased values vs subset-union.
    for s in supports:
        assert set(anyfree[s])=={p for w,p in cases if all(w[k]==v[k] for k in v if k not in s)}
    def certify(prop):
        def opposite(s):
            return next((dict(replace=d,points=p) for p,d in anyfree[frozenset(s)].items() if prop(p)!=prop(orig)),None)
        safe=[s for s in supports if opposite(v.keys()-s) is None]
        minimal=[s for s in safe if not any(t<s for t in safe)]
        assert minimal and all(any(t<=s for t in minimal)==(s in safe) for s in supports)
        locks=[]
        for s in minimal:
            drop={k:opposite((v.keys()-s)|{k}) for k in sorted(s)}
            assert all(w and k in w['replace'] and set(w['replace'])&s=={k} for k,w in drop.items())
            locks.append(dict(keep=sorted(s),drop=drop))
        return locks
    groups={k:frozenset([k]) for k in v}
    groups.update({'free-pair:'+k:frozenset(ab) for k,ab in g.items()})
    def info(s):
        return [dict(points=p,replace=d,alarm=alarm(p)) for p,d in sorted(anyfree[s].items())]
    return dict(values=v,original=orig,alarm=alarm(orig),worlds=len(cases),subsets=len(supports),
                alarm_locks=certify(alarm),table_locks=certify(lambda p:p),
                releases={k:info(s) for k,s in groups.items()},erase=info(frozenset(v)))

def collect():
    src=read('../sources.json')['rows']; manifest=line('../manifest.jsonl'); cores=read('../coverage-v1/basis.json')['cores']
    old=list(csv.DictReader(open('../coverage-v1/status.tsv'),delimiter='\t'))
    ids=read('../group.json')['ids']; assert len(ids)==len(set(ids))==138
    cache={}; counts=Counter(); stats=Counter(); rows=[]
    for i,s,m,t in zip(ids,src,manifest,old,strict=True):
        assert i==s['id']==m['original_id']==t['original_id'] and t['status']=='complete'
        k=m['variants']['original'];steps=s['statement'][1]['steps']
        assert k==hashlib.sha256(enc({'steps':steps}).encode()).hexdigest()
        counts[k]+=1
        if k not in cache:cache[k]=dict(encoded=profile(steps,False),typed=profile(steps,True))
        entry={'id':i,'status':'complete','form':k,'doc':read_scope[i]['scope']['doc']}
        for name,p in cache[k].items():
            assert p['original']==tuple(map(tuple,m['fixed_points'])) and p['alarm']==(m['global_results']['original']=='sat')
            if name=='encoded':
                assert {e['alarm'] for e in p['erase']}=={True,False}
                if not p['alarm']:
                    assert {frozenset(c['keep']) for c in p['alarm_locks']}=={frozenset(c)-{'lower','upper'} for c in cores[k]}
                assert set(p['releases'])==((m['free'].keys()-{'lower','upper'})|m['paired'].keys())
                # Dropping an axis bound permits -1 or 2 where all original guards miss.
                assert m['free']['lower']==m['free']['upper']=='sat'
            for obj in ('alarm','table'):
                entry[name+'_'+obj+'_cores']=len(p[obj+'_locks'])
                stats[name+'_'+obj+'_cores']+=len(p[obj+'_locks'])
            for pair in [False,True]:
                flags=[];label=name+('_paired' if pair else '_single')
                for tag,answers in p['releases'].items():
                    if tag.startswith('free-pair:')!=pair:continue
                    outcomes={a['alarm'] for a in answers}
                    if name=='encoded':
                        saved=(m['paired'] if pair else m['free'])[tag]
                        assert (True in outcomes)==(saved=='sat')
                    effect='alarm' if len(outcomes)>1 else 'table' if len(answers)>1 else 'none'
                    stats[label+'_'+effect]+=1
                    if effect!='none':flags.append(tag+':'+effect)
                entry[label]=','.join(flags) or '-'
        rows.append(entry)
    assert len(cache)==4
    return dict(profiles=cache,uses=counts,counts=stats,rows=rows)
read_scope=read('../scope.json')['rows']
a=collect()
if sys.argv[1:]==['tsv']:
    w=csv.DictWriter(sys.stdout,fieldnames=list(a['rows'][0]),delimiter='\t',lineterminator='\n'); w.writeheader();w.writerows(a['rows'])
else:
    assert not sys.argv[1:];a.pop('rows');print(enc(a))
