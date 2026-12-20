"""Negative controls for order and loss of one guard."""
import sys,json,hashlib,runpy,collections,random
from pathlib import Path as P
from copy import deepcopy
assert __debug__
read=lambda f:json.loads(P(f).read_bytes())
lines=lambda f:list(map(json.loads,P(f).read_bytes().splitlines()))
enc=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'))
h=lambda x:hashlib.sha256(enc(x).encode()).hexdigest()
ids=P('ids.txt').read_text().splitlines()
assert read('group.json')['ids']==ids and len(set(ids))==len(ids)==399
actual=read('sources.json')['rows'];q=list(map(json.loads,sys.stdin))
M=lines('candidate.jsonl');V=lines('reviews.jsonl');R=lines('plain.jsonl')
C=read('cores.json');forms=collections.defaultdict(list);by={};hist=collections.Counter()
for i,s,m,v,r,q0 in zip(ids,actual,M,V,R,q,strict=True):
    assert s['id']==q0['id']==m['original_id']==v['id']==r['original_id']==i
    assert s['quality']==q0 and q0['version']=='v3' and q0['q']==0 and q0['diagnostic']=='plain'
    assert m['before']==m['after']=={k:q0[k] for k in m['before']}
    assert all(x in m['before'] for x in ('points','failed','verified','evidence','remaining','excellent','q','version'))
    assert not q0['excellent'] and m['new_id'] is None and m['action']==r['disposition']==v['decision']=='retire'
    assert v['status']==r['status']=='complete' and m['source']==s['record_sha256']
    assert v['cc']==r['country']==m['country']==s['cc'] and len(v['review'])==19
    assert sorted(v['review'])==['L%03d'%j for j in range(1,20)]
    a=m['variants'];k=a['original'];hist['pair_overlap']+=int({a['original'],a['suppliedTwin']}=={a['plant'],a['clean']})
    assert k==h(s['statement'][1]) and m['fixed_points']==r['fixed_points']
    assert (k in C)==(m['global_results']['original']=='unsat')
    forms[k].append(i);by[i]=s
assert len(C)==2 and len(forms)==6
for cases in C.values():
    assert len(cases)==4 and len({tuple(sorted(c)) for c in cases})==4
    for c in cases:
        for k,(x,a,b,u,w) in c.items():
            assert a<=b and u<=w and not (a<=x<=b or u<=x<=w)
            flags=dict(lower=x>=0,upper=x<=1,no0_0_from=a==0,no0_0_to=b==0,yes0_0_from=u==1,yes0_0_to=w==1)
            assert not flags[k] and all(flags[t] for t in c if k!=t);hist['core_witnesses']+=1
# Totalize at first step with the supplied point-specific resets, leaving the original
# chain intact. Put a fresh inversion last. Swapping it to the front must change BOTH
# singleton values, but cannot change the global answer. Independently omit one
# point-specific guard. The hole has zero fixed points for odd parity, two for even.
def probes(rule):
    first,*tail=deepcopy(rule['steps'])
    assert first['yes'] in ([],[[1,1]]) and first['no'] in ([],[[0,0]])
    assert all(t==dict(yes=[],no=[],otherwise='copy') for t in tail)
    first.update(yes=[[1,1]],no=[[0,0]])
    inv=dict(yes=[],no=[],otherwise='invert')
    clean=[first,*tail,inv]; expected=[[1],[0]]
    yield 'clean',clean,expected
    yield 'front',[inv,first,*tail],[[0],[1]]
    for x in [0,1]:
        steps=deepcopy(clean);steps[0]['yes' if x else 'no']=[]
        changed=deepcopy(expected);changed[x]=[] if first['otherwise']=='copy' else [0,1]
        yield 'drop'+str(x),steps,changed
# No answers or source labels provided to either implementation.
run=runpy.run_path('../tools/plain_circle_a1.py')['run']
def packed(steps):return run(dict(id='test',cc=None,statement=[[0,1],dict(steps=steps)]))['fixed_points']
def reverse(steps):
    result=[]
    for x in (0,1):
        # Pull a desired bit backwards to a set of admissible starts.
        starts=[]
        for b in (0,1):
            ok={b}
            for t in reversed(steps):
                if any(a<=x<=z for a,z in t['yes']):ok={0,1} if 1 in ok else set()
                elif any(a<=x<=z for a,z in t['no']):ok={0,1} if 0 in ok else set()
                elif t['otherwise']=='invert':ok={1-v for v in ok}
            if b in ok:starts.append(b)
        result.append(starts)
    return result
pairs={};refs={};batch=[];seen=set()
for k,group in sorted(forms.items()):
    for i,j in zip(group,group[1:]+group[:1]):
        assert i!=j and by[i]['statement']==by[j]['statement']
        rule=by[i]['statement'][1];f=packed(rule['steps'])
        assert reverse(rule['steps'][::-1])==f;hist['original_reverse_invisible']+=1
        cases={}
        for label,steps,points in probes(rule):
            cases[label]=dict(steps=steps,expected=points);seen.add(h(steps));batch.append((steps,points,label))
        tag=h(cases);assert pairs.setdefault(tag,cases)==cases
        refs[i]=dict(original_id=i,other_exact_id=j,control_set=tag)
random.Random(0xee5c).shuffle(batch)
inputs=[steps for steps,_,_ in batch]
A=list(map(packed,inputs));B=list(map(reverse,inputs))
for a,b,(_,expected,label) in zip(A,B,batch,strict=True):
    assert a==b==expected
    assert (all(len(f)==1 for f in a))==(label in ['clean','front'])
    assert (a==[[1],[0]])==(label=='clean')
    hist[label]+=1
hist.update(distinct_programs=len(seen),distinct_control_sets=len(pairs),scorer_matches=len(q),labels=len(set(s['cc'] for s in actual)))
print(enc(dict(counts=hist,controls=pairs)))
for i in ids:print(enc(refs[i]))
print(enc(hist),file=sys.stderr)
