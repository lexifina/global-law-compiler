"""Per-ID review decisions from pinned evidence. Does not write to scorer or register."""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
import json,hashlib
assert __debug__
def read(path,d):
    b=Path(path).read_bytes();assert hashlib.sha256(b).hexdigest()==d;return b
src=json.loads(read('../sources.json','938d74cdc88eda41e4915cb1ed79c175622aa6b1948864d1802310ec2d1cc50b'))['rows']
manifest=list(map(json.loads,read('../manifest.jsonl','974fbd73612215e9c618c65cc49994239b34160830289a94770dcd2f1730a2cf').splitlines()))
obs=json.loads(read('../observations.json','7644adaa78b27331011be0e6e666f6fd3fe0e8fedb3958b5c0aafd8ac58aeac3'))
plan=json.loads(read('../plan.json','586a0b2e2e323cc1bdf64119e625a8a457f07dd791ffb2eaba023b9fe415a03f'))
# For the ONLY two original UNSAT forms: each guard is a singleton, one at 0, one at 1.
# Compute all subset-minimal locks making a hole impossible, with interval order fixed.
# Enumerate representative integers -1,0,1,2: when x is 0 or 1, clipping endpoints preserves
# <= and the axis/endpoint locks. To preserve strict separation from an exterior x one
# can instead set every unlocked endpoint to its ORIGINAL value: x outside is uncovered.
keys=['lower','upper','no0_0_from','no0_0_to','yes0_0_from','yes0_0_to']
def cores():
    cases=[]
    for x,a,b,c,d in product(range(-1,3),repeat=5):
        if a>b or c>d or a<=x<=b or c<=x<=d:continue
        flags=[x>=0,x<=1,a==0,b==0,c==1,d==1]
        cases.append(({key for key,ok in zip(keys,flags) if ok},[x,a,b,c,d]))
    def counter(sub):return next((w for f,w in cases if f.issuperset(sub)),None)
    answer=[]
    for n in range(len(keys)+1):
        for sub in combinations(keys,n):
            if counter(sub) is not None:continue
            drops={k:counter(set(sub)-{k}) for k in sub}
            if all(drops.values()):answer.append(drops)
    assert len(answer)==4
    for c in answer:
        assert set(keys[:2])<=c.keys() and len(c)==4
        assert len(set(keys[2:4])&c.keys())==len(set(keys[4:])&c.keys())==1
    return answer
minimal=cores()
# Keep per ID an evidence pointer by canonical check key rather than copying the same cores.
canonical={};forms=Counter(m['check_id'] for m in manifest)
assert len(src)==len(manifest)==399
for s,m in zip(src,manifest):
    i=s['id'];k=m['variants']['original'];z=obs[k];v=m['variants'];r=m['global_results'];q=s['quality'];p=m['fixed_points']
    assert i==m['original_id']==q['id'] and m['country']==s['cc'] and p==plan[k]['expected_fixed_points']
    assert m['check_id']=='plain:bool2:'+k and m['same_formula_count']==forms[m['check_id']]
    assert q['diagnostic']=='plain' and q['remaining']==['L014'] and m['before']==m['after']=={key:q[key] for key in m['before']}
    assert q['q']==0 and not q['excellent'] and m['action']=='retire'
    assert all(obs[f]['hit']==r[tag] for tag,f in v.items())
    assert z['background']=='sat' and r['plant']=='sat' and r['clean']=='unsat'
    assert all(z['erase:'+axis+':'+t]=='sat' for axis,t in product(('True','False'),('hit','unique')))
    assert r['original']!=r['suppliedTwin'] and r['identity']==r['original']
    assert all(r[f]==r['original'] for f in r if f.startswith('flip'))
    assert all(value==z['hit'] for slot,value in m['free'].items() if slot not in keys[:2])
    sat=z['hit']=='sat';steps=s['statement'][1]['steps'];assert steps==plan[k]['steps']
    if not sat:
        assert steps[0]['no']==[[0,0]] and steps[0]['yes']==[[1,1]]
        assert all(not t['yes'] and not t['no'] for t in steps[1:])
        assert set(keys)<=m['free'].keys() and len(m['paired'])==2 and set(m['paired'].values())=={'sat'}
        canonical[k]=minimal
    reviews=['only two scenario indices','guard union decides','one producer: no independent control',
      'labels excluded from plain inputs','scenario inhabited; legal possibility unverified',
      'guard fixes uniqueness where present','legal definition not tested',
      'producer endpoints and fallback',m['same_formula_group_sample'],'no admitted proof use',
      dict(twin='changes',unchanged_fallbacks=len(steps),hidden=sum(plan[v[tag]]['expected_fixed_points']!=p for tag in v if tag.startswith('flip'))),
      'SAT background',('SAT: no UNSAT core' if sat else 'derived minimal locks: cores.json#'+k),
      'same reading','legal input binding unverified',dict(redundant_single_slots=len(m['free'])-2),
      'two-point plain enumeration, not literal number pair',s['provenance'],'both directions SAT with or without axis']
    assert len(reviews)==19
    print(json.dumps(dict(id=i,cc=s['cc'],family=q['family'],status='complete',decision='retire',
      historical=q['original'],review={'L%03d'%j:r for j,r in enumerate(reviews,1)}),sort_keys=True,separators=(',',':')))
assert len(canonical)==2
import sys
print(json.dumps(canonical,sort_keys=True,indent=1),file=sys.stderr)
