"""Synthetic endpoint controls for retired programs only."""
import collections, csv, hashlib, json, random, runpy, sys
from pathlib import Path
from copy import deepcopy
assert __debug__
P=Path('..')
def load(f): return json.loads((P/f).read_bytes())
def lines(f): return list(map(json.loads,(P/f).read_bytes().splitlines()))
def enc(x): return json.dumps(x,sort_keys=True,separators=(',',':'))
def sha(x): return hashlib.sha256(x).hexdigest()
def indexed(rows,k,ids):
    assert [r[k] for r in rows]==ids
    return {r[k]:r for r in rows}
ids=load('group.json')['ids']
assert len(set(ids))==len(ids)==399
assert sha(('\n'.join(ids)+'\n').encode())=='620aacac997244d720c114c2268490e290e5d1759434a08a38f6f551bea700ea'
if sys.argv[1:]==['ids']:
    print(*ids,sep='\n');sys.exit()
assert not sys.argv[1:]
src=indexed(load('sources.json')['rows'],'id',ids)
M=indexed(lines('manifest.jsonl'),'original_id',ids)
V=indexed(lines('validation-v1/reviews.jsonl'),'id',ids)
R=indexed(lines('plain-v1/rows.jsonl'),'original_id',ids)
Q=indexed(list(map(json.loads,sys.stdin)),'id',ids)
program=runpy.run_path('../../tools/plain_circle_a1.py')
run=program['run']
cohorts=collections.defaultdict(list); counts=collections.Counter(); old_pairs=0
old_tables=set();old_keys=set(load('plan.json')); peers={}
for i in ids:
    s,m,v,r,q=src[i],M[i],V[i],R[i],Q[i]
    assert q==s['quality'] and q['q']==0 and not q['excellent']
    assert m['before']==m['after']=={k:q[k] for k in m['before']}
    assert q['remaining']==['L014'] and q['diagnostic']=='plain'
    assert s['cc']==r['country']==v['cc']==m['country'] and v['status']==r['status']=='complete'
    assert v['family']==q['family']=='kit:circle'
    assert set(v['review'])=={f'L{n:03}' for n in range(1,20)}
    assert m['action']==r['disposition']==v['decision']=='retire' and m['new_id'] is None
    assert m['why'] and m['explanation'] and m['change'] and m['source']==s['record_sha256']
    assert run(s)==r and r['check_id']==m['check_id'] and r['fixed_points']==m['fixed_points']
    counts[s['cc'],('none' if r['missing'] else 'two' if r['multiple'] else 'unique_only')]+=1
    cohorts[m['check_id']].append(i)
    a=m['variants'];old_pairs+=int({a['clean'],a['plant']}=={a['original'],a['suppliedTwin']})
    old_tables.add(enc(r['fixed_points']))
    old_tables.add(enc(run(dict(s,statement=[[0,1],s['twin']['rules']]))['fixed_points']))
assert len(old_tables)==4 and old_pairs==372
scope=list(csv.DictReader((P/'plain-v1/scope.tsv').open(),delimiter='\t'))
assert len(scope)==len(set(c for c,k in counts))==50
assert {s['cc'] for s in scope}=={c for c,k in counts}
for s in scope:
    row={k:counts[s['cc'],k] for k in ('none','two','unique_only')}
    assert s['status']=='complete' and all(int(s[k])==n for k,n in row.items()) and sum(row.values())==int(s['retired'])
for form,members in cohorts.items():
    for i,j in zip(members,members[1:]+members[:1]):
        assert i!=j and src[i]['statement']==src[j]['statement'] and M[i]['fixed_points']==M[j]['fixed_points']
        peers[i]=j
assert len(cohorts)==6 and len(peers)==len(set(peers.values()))==399

# With the first step reset over [0,1], both inputs must converge to b.
# Shorten ONE endpoint: at the old anchor, leave a copy or inversion uncovered.
# No supplied worked result/twin controls the choice. Preserve all trailing steps.
def make(statement):
    dom,rule=statement;first,*tail=rule['steps']
    assert dom==[0,1] and first['no'] in ([],[[0,0]]) and first['yes'] in ([],[[1,1]])
    assert first['no'] or first['yes']
    assert all(t==dict(yes=[],no=[],otherwise='copy') for t in tail)
    b=0 if first['no'] else 1
    guard='yes' if b else 'no'
    for mode in ('copy','invert'):
        clean=deepcopy(rule);t=clean['steps'][0];t.update(yes=[],no=[],otherwise=mode);t[guard]=[[0,1]]
        fault=deepcopy(clean);fault['steps'][0][guard][0][b]=1-b
        expected=[[b],[b]]; changed=deepcopy(expected); changed[b]=[0,1] if mode=='copy' else []
        yield b,mode,clean,fault,expected,changed

def scalar(rule):
    def end(x,value):
        for t in rule['steps']:
            if any(a<=x<=z for a,z in t['yes']):value=1
            elif any(a<=x<=z for a,z in t['no']):value=0
            elif t['otherwise']=='invert':value=1-value
        return value
    return [[v for v in (0,1) if end(x,v)==v] for x in (0,1)]

def rulesha(rule): return sha(enc(rule).encode())
controls={}; links={}; cases=[]; checks=collections.Counter()
for form,members in sorted(cohorts.items()):
    for i in members:
        links[i]=[]
        for x,mode,clean,fault,cf,ff in make(src[i]['statement']):
            assert {rulesha(clean),rulesha(fault)}.isdisjoint(old_keys)
            assert {enc(cf),enc(ff)}.isdisjoint(old_tables)
            assert cf[1-x]==ff[1-x] and cf[x]!=ff[x]
            replay=(f'At {x} the clean rule fixes only {x}. The shortened interval excludes {x}; '+
                    ('both starts now return.' if mode=='copy' else 'neither start now returns.')+
                    f' At {1-x} both versions fix only {x}.')
            record=dict(clean=clean,fault=fault,expected_clean=cf,expected_fault=ff,x=x,mode=mode,replay=replay)
            key=sha(enc(record).encode()); links[i].append(key)
            assert controls.setdefault(key,record)==record
            cases.extend([(clean,cf,'clean'),(fault,ff,mode)])
random.Random(0x0041620a).shuffle(cases)
# Separate predictions from the answer key. New synthetic controls run in plain code only.
def predict(rule):
    return run(dict(id='synthetic',cc=None,statement=[[0,1],rule]))['fixed_points']
payload=[r for r,_,_ in cases]
A=list(map(predict,payload));B=list(map(scalar,payload))
for a,b,(_,target,label) in zip(A,B,cases,strict=True):
    assert a==b==target
    assert (all(len(d)==1 for d in a))==(label=='clean')
    checks[label]+=1
for k,record in controls.items():
    cf,ff=record['expected_clean'],record['expected_fault']
    assert predict(record['clean'])!=ff and predict(record['fault'])!=cf
assert checks==dict(clean=798,copy=399,invert=399)
assert len(controls)==6
print(enc(dict(controls=controls)))
for i in ids:
    print(enc(dict(id=i,other_id=peers[i],cc=src[i]['cc'],check_id=M[i]['check_id'],controls=links[i],status='complete',action='retire')))
print(f'{len(ids)} live scorer records identical; 50 labels; {len(ids)} other-ID peers. Prior pair overlaps: {old_pairs}.',file=sys.stderr)
print(f'{len(controls)} distinct pairs; {len(set(map(enc,payload)))} distinct new programs; {dict(sorted(checks.items()))}; 1596/1596 predictions per implementation; all swaps rejected.',file=sys.stderr)
