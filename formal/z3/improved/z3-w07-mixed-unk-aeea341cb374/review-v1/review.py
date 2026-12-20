"""proofimp-z3-20261217-1140
Evidence for retirement, not a score packet. No approvals or official code changes.
"""
import collections,gzip,json,re,sys
from pathlib import Path as P
sys.path.insert(0,'../../tools')
from sequence_equiv1 import H,enc,lift
from sequence_cores1 import review,catalog
assert __debug__
mode,=sys.argv[1:];assert mode in ['record','check']
assert H(P('names.json').read_bytes().strip())=='1563e44dd55ea8cd54559d8e28ccd5952554a4956c07a734442ea9eae3fc93f3'
names=json.loads(P('names.json').read_bytes());assert list(names)==[f'L{j:03}' for j in range(1,20)]
ids=P('../ids').read_text().splitlines();assert len(set(ids))==len(ids)==78
rows=json.load(gzip.open('../sources.json.gz'))['rows'];assert [r['id'] for r in rows]==ids
def index(path):
    lines=list(map(json.loads,P(path).read_bytes().splitlines()));assert [r['id'] for r in lines]==ids
    return dict(zip(ids,lines,strict=True))
plain=index('../plain.jsonl');status=index('../all-inputs-v1/status.jsonl')
# Only raw expressions go into the ranking check. Never consume family, label, or sign here.
def forecast(t):
    ints=list(map(int,re.findall(r'\(= p__\d+ (\d+)\)',t)))
    if '(distinct ' in t:
        arr=sorted(ints);ok=all(b>a for a,b in zip(arr,arr[1:]))
    else:
        origin=ints.pop();ok=all(k==origin for k in (t-j for j,t in enumerate(ints)))
    return 'sat' if ok else 'unsat'
pred=[forecast(r['row']['statement']) for r in rows]
ident=collections.defaultdict(list);flags=collections.Counter()
for src in rows:
    sha=H(src['row']['statement'].encode());ident[sha].append(src['id'])
    flags[sha]+=int(json.loads(src['row']['evidence'])['routing'][0]['dup'])
assert all(flags[h]==len(v)-1 for h,v in ident.items())

def diagnosis(r,ans):
    i=r['id'];p=plain[i];q=r['quality'];a=r['row'];t=status[i];e=json.loads(a['evidence']);u,=e['routing'];d,=e['double']
    f,n,v,s=lift(r);k=i.split(':')[2];label=i.split(':')[3];form=a['statement'];sig=H(form.encode());scope=json.loads(a['composition'])
    assert sig==u['sha']==t['statement'] and e['formula']==form and len(form)==u['chars']
    assert label==a['claim'] and a['actual']==ans+' on supplied values only; see formula and controls.'
    assert scope['reading']=='Supplied' and not scope['countable'] and 'no independent text mapping' in scope['graph']
    direct=e['direction_review'];assert not direct['references'] and 'Neither tests intended numbering convention' in direct['sat_means']
    assert direct['observed']==direct['predicted']==u['attempt']==d['status']==d['second']==e['r']==ans==p['query']==t['query']
    assert e['opp']!=ans and e['opp'] in ('sat','unsat') and e['goal']==e['box']==e['erased']=='sat'
    assert v==p['values']==e['reader'][label] and p['swap_goal']==p['adjacent_only']==ans
    assert bool(e['w'])==(ans=='sat')
    if e['w']:
        assert sorted((int(j),int(x)) for j,x in re.findall(r'p__(\d+) = (\d+)',e['w']))==list(enumerate(v))
    slots=v+([s]+[1]*(n-1) if f=='next' else [])
    assert d['slots']==[f'{b} == slot_{j}' for j,b in enumerate(slots)]
    row=review(f,v,s,'row',e['core'],e['drops'],ans);slot=review(f,v,s,'slot',d['core'],d['drop'],ans)
    assert row['minimal']==p['core_minimal'] and row['reported']==p['core'] and d['erased']==['sat','sat']
    assert (not row['unsat'])==(not slot['unsat'])==(ans=='sat')
    if ans=='unsat':assert any(j<n for j in row['reported']) and any(j<n for j in slot['reported'])
    alt='one_change' if label=='clean' else 'clean';other=f'w07:{f}:{k}:{alt}';assert plain[other]['query']!=ans
    assert any((x['id']==i for x in rows)) and r['tier']['group'] in ['plain','solver']
    alias=[j for j in ident[sig] if j!=i];pin=p['dispensable_pins'];redundant=[j for j,x in enumerate(d['drop']) if x==ans]
    fail='unsat' if ans=='sat' else 'sat'
    replacement='repair/route4.py:fixed'+(' via repair/plain.py:calc' if f=='distinct' else ' range')
    evidence=[
        ['limited',a['actual'],'No obligation established by this expression.'],
        ['not tautological','Both goal signs feasible without pins; supplied construction selects one.',p['erase_pass'],p['erase_fail']],
        ['shared controls',e['file'],k,label,'Both tests use the same scenario maker.'],
        ['calculation replayed without sign',ans,'Direction review has no independent text references.'],
        ['feasible premises',v,'All pins jointly hold; the goal is separate.'],
        ['fully determined',n,'No SAT bit asserted. Every position given.'],
        ['undiscriminating','Other family and adjacent-only both yield '+ans],
        ['supplied literals',slots],
        ['exact peers within group',alias,'routing duplicate flag',u['dup']],
        ['diagnostic consumer only',replacement,t['equivalence'],'No global absence claim.'],
        ['opposite twin',other,fail,'held equals one_change',p['one_change_is_held']],
        ['background satisfiable',e['box'],q['verified']],
        ['locked position in both reported cores' if row['reported'] else 'no negative core',row['reported'],slot['reported']],
        ['shared framing',scope['graph']],
        ['not factually verified',scope['guard']],
        ['same sign after deletion; SAT monotone on removal' if ans=='sat' else 'redundancy on negative',pin,redundant],
        ['plain reduction',replacement,'official L017 retained','L017' in q['remaining']],
        ['no independent complete byte binding',p['basis']],
        ['feasible after erasure',e['erased'],d['erased'],p['erase_pass']]]
    angles={'faithfulness':['block','L001','L014','L015','L018'],'reuse':['block','L009','L017'],
            'generality':['block','L006','L008','L016'],'robustness':['changes needed','L007','L011'],
            'scope':['block','L010','L015','L017']}
    return dict(id=i,complete=True,official_remaining=q['remaining'],signature=sig,tests=dict(zip(names,evidence,strict=True)),
                angles=angles,core_tables=[row,slot],explanation=p['explanation'],decision=t['decision'])
reviews=[diagnosis(r,b) for r,b in zip(rows,pred,strict=True)]
assert all(len(x['tests'])==19 and len(x['angles'])==5 for x in reviews)
seen=set();control=collections.Counter();stats=collections.Counter()
for r,x in zip(rows,reviews,strict=True):
    assert x['decision']=='retired_plain';f,n,v,s=lift(r);e=json.loads(r['row']['evidence']);d=e['double'][0]
    for c in x['core_tables']:
        m=c['mode'];key=(x['signature'],m)
        if key not in seen:
            stats['unique masks']+=c['masks'];stats['unique minimal conflicts']+=len(c['all_minimal']);seen.add(key)
        stats[m+' masks']+=c['masks'];stats[m+' core subsets']+=c['core_subsets']
        stats[f+' '+m+' '+str(c['minimal'])]+=1
        prefix='row' if m=='row' else 'bound';drops=e['drops'] if m=='row' else d['drop']
        actual=[prefix+str(j) for j in c['reported']];q=e['r']
        # Corrupt an answer bit and the reported conflict independently, for every ID and both modes.
        mutations={'flip release':(actual,['sat' if drops[0]=='unsat' else 'unsat']+drops[1:]),
                   'false conflict':([prefix+'0'],drops)}
        for tag,(mistake,bits) in mutations.items():
            try:review(f,v,s,m,mistake,bits,q)
            except AssertionError:control[m+' '+tag]+=1
            else:raise ValueError((x['id'],tag))
assert set(control.values())=={78} and len(control)==4
assert catalog.cache_info().misses==len(seen)==2*len(ident)
stats.update({'ids':len(ids),'diagnoses':19*len(reviews),'angle verdicts':5*len(reviews),
              'distinct signatures':len(ident),'excess occurrences':len(ids)-len(ident),
              'ids with peers':sum(len(l) for l in ident.values() if len(l)>1)})
for fn,data in [('review.jsonl',b''.join(map(enc,reviews))),('summary.json',enc(dict(totals=stats,rejections=control)))]:
    if mode=='record':
        with open(fn,'xb') as dst:dst.write(data)
    assert P(fn).read_bytes()==data
print(P('summary.json').read_text().strip())
