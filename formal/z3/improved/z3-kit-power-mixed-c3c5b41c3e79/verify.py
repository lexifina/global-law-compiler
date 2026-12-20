"""Offline cross-check. No kit, shared tools or scorer.
Different implementation of software relation, NOT an independent legal reading.
"""
from collections import Counter
from copy import deepcopy
from pathlib import Path
import json
assert __debug__

def vector(r,variant='exact'):
    out=[]
    for tick in (0,1):
        hit=False; empty=True
        for a in r['acts']:
            if tick not in range(a['when'][0],a['when'][1]+1):continue
            empty=False; permitted=False; same=False; here=False
            for g in r['grants']:
                equal=g['actor']==a['actor']
                current=tick in range(g['when'][0],g['when'][1]+1)
                same |= equal; here |= current; permitted |= equal and current
            if variant=='no_window': permitted=same
            if variant=='no_join': permitted=same and here
            hit |= not permitted
        out.append(hit or (empty and variant=='empty_is_hit'))
    return out

def compare(prev,now,equal='stable'):
    if any(now)!=any(prev):return 'global'
    return 'local' if now!=prev else equal

def count_fields(r,card,side,original):
    fields=card[side+'_fields']; drops=card[side]['drops']
    names={row['actor'] for rows in r.values() for row in rows}
    assert 'otherLabel' not in names
    # Only comparisons with 0 or 1 (also the unmodified endpoints) can change.
    N=10**30-1
    tests=[{a:1 for a in names|{'otherLabel'}},{-1:N,0:1,1:1,2:N-1}]
    seen=0
    for k,rows in r.items():
        for n,row in enumerate(rows):
            assert set(row['when'])<={0,1}
            slot=k+str(n);u=deepcopy(r); del u[k][n]; after=vector(u)
            assert drops[slot]==dict(after=after,change=compare(original,after,'none'),schema=bool(u[k]))
            for j,suffix in enumerate(['','_from','_to']):
                seen+=1; profile=fields[slot+suffix]; counts=Counter()
                for value,mult in tests[int(j!=0)].items():
                    u=deepcopy(r); edit=u[k][n]
                    if j: edit['when'][j-1]=value
                    else: edit['actor']=value
                    if edit==row:continue
                    effect='invalid' if edit['when'][0]>edit['when'][1] else compare(original,vector(u))
                    counts[effect]+=mult
                assert dict(counts)==profile['counts']
                assert profile['effect']==next(c for c in ['global','local','stable'] if counts[c])
    assert seen==len(fields)==3*len(drops)
    return seen

def check_controls(r,w,c):
    originals=[r,w,c['erased_clean'],c['erased_fault']]; v=list(map(vector,originals))
    assert v[2:]==c['predicted']==[[False,False],[True,True]]
    assert sorted(v[:2])==[[False,False],[False,True]]
    edited=deepcopy(originals[2]); edited['acts'][0]['actor']='Y';assert edited==originals[3]
    extra,=c['supplement'];u=extra['input']
    assert vector(u)==extra['expected']==[True,False]
    assert extra['kills']==c['pass_four']==['empty_is_hit','no_join','no_window']
    for mode in c['pass_four']:
        assert [vector(x,mode) for x in originals]==v
        assert vector(u,mode)==([True,True] if mode=='empty_is_hit' else [False,False])

def read(name):return map(json.loads,Path(name+'.jsonl').read_bytes().splitlines())
ids=Path('ids').read_text().splitlines(); fields=0;seen={};counts=Counter()
for i,s,c,m,b in zip(ids,read('sources'),read('cards'),read('manifest'),read('quality'),strict=True):
    assert i==s['original_id']==c['original_id']==m['original_id']==b['id']
    assert m['official_unchanged']==b and m['q_after']==m['q_before']==b['q']==0
    assert not b['excellent'] and not m['excellent_after'] and not m['excellent_before']
    assert m['disposition']=='retired_plain' and m['new_id'] is None
    q=s['record']['question']; assert q['domain']==[0,1]
    seal=s['record']['id'];first,p=seen.setdefault(seal,(i,q)); assert p==q and first==m['same_question_first']
    r=q['rules'];w=q['twin']['rules'];assert [q['domain'],r]==json.loads(s['audit_statement'])
    for side,table,key in [('base',r,'slots'),('twin',w,'twin_slots')]:
        assert vector(table)==c[key];fields+=count_fields(table,c,side,c[key])
    outcome='sat' if any(vector(r)) else 'unsat';counts[outcome]+=1
    assert b['query']==[outcome];check_controls(r,w,c['controls'])
assert len(set(ids))==len(ids)==202 and len(seen)==142 and counts=={'sat':192,'unsat':10} and fields==4770
print('Offline cross-check:',len(ids),'pairs,',len(seen),'seals,',fields,'field distributions,',fields//3,'deletions,',dict(counts))
