"""two-scenario plain regression program.
From a circle group: python3 ../tools/plain_circle_a1.py [--test]
Default reads group.json and sources.json only. No solver files required.
"""
import hashlib, json, sys
from pathlib import Path
from functools import lru_cache
from itertools import product
from copy import deepcopy
from collections import Counter


def need(b):
    if not b:
        raise ValueError('invalid two-scenario case or inconsistent result')


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':'))


def digest(b):
    return hashlib.sha256(b).hexdigest()


def coverage(intervals):
    need(type(intervals) is list)
    mask = 0
    for t in intervals:
        need(type(t) is list and len(t) == 2 and all(type(i) is int for i in t))
        a, b = t
        need(0 <= a <= b <= 1)
        mask |= (1 << (b+1)) - (1 << a)
    return mask


def compile_step(step):
    need(type(step) is dict and set(step) == {'yes','no','otherwise'})
    need(step['otherwise'] in ('copy','invert'))
    return coverage(step['yes']), coverage(step['no']), 3 * (step['otherwise'] == 'invert')


# Each bit is a scenario. y = (start & dependent) XOR offset.
def advance(state, op):
    dependent, offset = state
    yes, no, invert = op
    passthrough = 3 & ~(yes | no)
    return dependent & passthrough, yes | (passthrough & (offset ^ invert))


def points(state):
    d, o = state
    # A dependent bit with offset 1 is inversion; offset 0 is identity.
    return tuple(tuple(b for b in (0,1) if not (((d & (3*b)) ^ o ^ (3*b)) >> x) & 1)
                 for x in (0,1))


@lru_cache(None)
def compute(ops):
    state = (3, 0)
    for op in ops:
        state = advance(state, op)
    return points(state)


def run(row):
    domain, rule = row['statement']
    need(canonical(domain) == '[0,1]' and type(rule) is dict and set(rule) == {'steps'})
    need(type(rule['steps']) is list)
    ops = tuple(map(compile_step, rule['steps']))
    p = compute(ops)
    return dict(original_id=row['id'], country=row['cc'], status='complete',
                disposition='retire', check_id='plain:bool2:'+digest(canonical(rule).encode()),
                fixed_points=list(map(list,p)), missing=[x for x,f in enumerate(p) if not f],
                multiple=[x for x,f in enumerate(p) if len(f)==2])


def compare(computed, incumbent):
    for a,b in [('original_id','original_id'),('country','country'),('disposition','action'),
                ('check_id','check_id'),('fixed_points','fixed_points')]:
        need(canonical(computed[a]) == canonical(incumbent[b]))
    need(incumbent['global_results']['original'] == ('sat' if computed['missing'] or computed['multiple'] else 'unsat'))


def exhaustive():
    # All paired Boolean maps, including maps not seen among these records.
    # Convert each to a state using the two images of each scenario, then
    # compare one compiled transition against literal conditional execution.
    spans = [[], [[0,0]], [[1,1]], [[0,1]]]
    count = 0
    for out in product((0,1), repeat=4):
        state = (sum((out[2*x]^out[2*x+1]) << x for x in (0,1)), out[0]+2*out[2])
        need(points(state) == tuple(tuple(b for b in (0,1) if out[2*x+b] == b) for x in (0,1)))
        for yes,no,f in product(spans, spans, ('copy','invert')):
            op = compile_step(dict(yes=yes,no=no,otherwise=f))
            dep,off = advance(state,op)
            for x,b in product((0,1), repeat=2):
                y = out[2*x+b]
                if any(a<=x<=z for a,z in yes): y=1
                elif any(a<=x<=z for a,z in no): y=0
                elif f=='invert': y=1-y
                need(((((dep>>x)&1)*b) ^ ((off>>x)&1)) == y)
                count+=1
    need(compute(()) == ((0,1),(0,1)))
    need(coverage([[1,1],[0,0],[0,0]]) == 3)
    return count


def reject(func,*args):
    try: func(*args)
    except ValueError: return 1
    raise RuntimeError('corruption survived')


def test(rows, results):
    stats=Counter()
    stats['transition_bits']=exhaustive()
    manifest=list(map(json.loads,Path('manifest.jsonl').read_text().splitlines()))
    for r,c,m in zip(rows,results,manifest,strict=True):
        compare(c,m)
        stats['reference_matches']+=1
        t=r['twin']; x=t['x']
        twin=run(dict(r,statement=[[0,1],t['rules']]))
        need((len(c['fixed_points'][x])==1) != (len(twin['fixed_points'][x])==1))
        stats['twin_swaps']+=1
        for i in (0,1):
            fault=deepcopy(c)
            # Change only a fixed set; leave the old global result attached.
            fault['fixed_points'][i]={():[0,1],(0,1):[],(1,):[0],(0,):[1]}[tuple(fault['fixed_points'][i])]
            stats['rejected_same_global']+=reject(compare,fault,m)
        # A fallback edit must never return the prior rule's digest. The
        # point sets may or may not change: compare to a fresh cache bypass.
        for n in range(len(r['statement'][1]['steps'])):
            changed=deepcopy(r);st=changed['statement'][1]['steps'];s=st[n]
            s['otherwise']='copy' if s['otherwise']=='invert' else 'invert'
            new=run(changed);need(new['check_id']!=c['check_id'])
            need(new['fixed_points']==list(map(list,compute.__wrapped__(tuple(map(compile_step,st))))))
            stats['changed_keys']+=1
            stats['changed_sets']+=int(new['fixed_points']!=c['fixed_points'])
    for bad in ([[1,0]],[[-1,0]],[[0,2]],[[False,1]],[[0.0,1]],[[]]):
        stats['bad_intervals_rejected']+=reject(coverage,bad)
    return dict(stats)


def main():
    g=json.loads(Path('group.json').read_bytes())
    rows=json.loads(Path('sources.json').read_bytes())['rows']
    ids=[r['id'] for r in rows];need(ids==g['ids'] and len(ids)==len(set(ids))==g['items'])
    need(g['group'].endswith(digest(('\n'.join(ids)+'\n').encode())[:12]))
    results=list(map(run,rows))
    if sys.argv[1:]==['--test']:
        profile=compute.cache_info()
        print(canonical(dict(test(rows,results),base_hits=profile.hits,base_misses=profile.misses)))
    else:
        need(len(sys.argv)==1)
        for c in results: print(canonical(c))

if __name__=='__main__': main()
