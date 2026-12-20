"""Plain, finite order-type audit of original statement inputs.
No formula generator or upstream expected outputs in the enumerator. See README.md.
"""
import hashlib, itertools, json, sys, collections
from pathlib import Path
assert __debug__ and sys.argv[1:] in ([],['--create'])
def pin(name,digest):
    b=Path('..',name).read_bytes();assert hashlib.sha256(b).hexdigest()==digest
    return b
sources=json.loads(pin('sources.json','5fde8023c3bb523f3dd7e7b43626790909851f7f14e9c6acb154e8b4219033e3'))['rows']
R=(-1,0,1,2)
def extract(rule):
    base={};keys=[]
    for j,s in enumerate(rule['steps']):
        assert s['otherwise'] in ('copy','invert')
        base['flip'+str(j)]=s['otherwise']=='invert'
        for kind in ('yes','no'):
            assert len(s[kind])<=1
            if not s[kind]:continue
            (a,b),=s[kind];assert 0<=a<=b<=1
            k=kind+str(j)+'_0';keys.append((j,kind,k))
            base[k+'_from']=a;base[k+'_to']=b
    assert keys
    return base,keys,len(rule['steps'])
def compare(rule):
    base,keys,n=extract(rule)
    def evaluate(v,domain=(0,1)):
        # A set of directed pairs (start,current), never a label, solver status or count.
        result=[]
        for x in domain:
            graph={(0,0),(1,1)}
            for j in range(n):
                on={side for i,side,k in keys if i==j and v[k+'_from']<=x<=v[k+'_to']}
                def nextbit(t):
                    if 'yes' in on:return 1
                    if 'no' in on:return 0
                    return 1-t if v['flip'+str(j)] else t
                graph={(a,nextbit(b)) for a,b in graph}
            result.append(sorted(a for a,b in graph if a==b))
        return result
    def hit(t):return any(len(row)!=1 for row in t)
    first=evaluate(base);original=hit(first)
    # Each set of changed slots has one replayable representative for each observed output.
    effects={};worlds=0
    for values in itertools.product(*[(False,True) if k.startswith('flip') else R for k in base]):
        v=dict(zip(base,values))
        if any(v[k+'_from']>v[k+'_to'] for _,_,k in keys):continue
        worlds+=1;t=evaluate(v);d={k:b for k,b in v.items() if b!=base[k]}
        assert hit(t)==any(not any(v[k+'_from']<=x<=v[k+'_to'] for _,_,k in keys) for x in (0,1))
        effects.setdefault((frozenset(d),str(t)),(d,t))
    def analyze(slots):
        witnesses={}
        for d,t in effects.values():
            if not slots.issuperset(d):continue
            for name,diff in [('table',first!=t),('hit',original!=hit(t))]:
                if diff and name not in witnesses:witnesses[name]=dict(set=d,points=t)
        for name,w in witnesses.items():
            assert evaluate(base|w['set'])==w['points']
        return witnesses
    free={k:analyze({k}) for k in base}
    pair={k:analyze({k+'_from',k+'_to'}) for _,_,k in keys}
    # Minimal sets of input facts preserving a specified answer for every completion.
    def cores(target):
        found=[];results=[]
        for m in range(len(base)+1):
            for c in itertools.combinations(base,m):
                C=set(c)
                if any(K<=C for K in found):continue
                if target in analyze(base.keys()-C):continue
                found.append(C);deletions={}
                for k in c:
                    w=analyze(base.keys()-(C-{k}))[target]
                    assert k in w['set'] and not set(w['set'])&(C-{k})
                    deletions[k]=w
                results.append(dict(locks=list(c),deletions=deletions))
        assert found
        return results
    # Construct opposing fixed-domain examples after erasing all values.
    erasures={}
    for b,label in [(0,'hit'),(1,'all_unique')]:
        v={k:(False if k.startswith('flip') else b if k.endswith('_to') else 0) for k in base}
        t=evaluate(v);assert hit(t)==(not b)
        exterior=[-1,2];ext=evaluate(v,exterior)
        assert all(len(row)!=1 for row in ext)
        erasures[label]=dict(set=v,points=t,exterior=ext)
    return dict(base=base,table=first,hit=original,some_unique=any(len(row)==1 for row in first),
                all_unique=all(len(row)==1 for row in first),worlds=worlds,free=free,pair=pair,
                table_cores=cores('table'),hit_cores=cores('hit'),erased=erasures)
enc=lambda a:json.dumps(a,sort_keys=True,separators=(',',':'))
forms={};answer={};ids=[]
for s in sources:
    domain,r=s['statement'];assert domain==[0,1];ids.append(s['id'])
    k=hashlib.sha256(enc(r).encode()).hexdigest()
    assert forms.setdefault(k,r)==r
    if k not in answer:answer[k]=compare(r)
assert len(answer)==6 and len(set(ids))==len(ids)==399
# Compare computed results with the incumbent only after complete enumeration.
M=list(map(json.loads,pin('manifest.jsonl','e5b68f721c0110378383c8844089be9c949f6290c74beaeb26fbfdeed4c1a431').splitlines()))
O=json.loads(pin('observations.json','7644adaa78b27331011be0e6e666f6fd3fe0e8fedb3958b5c0aafd8ac58aeac3'))
stats=collections.Counter();by=[]
for s,m in zip(sources,M,strict=True):
    assert s['id']==m['original_id'];k=m['variants']['original'];assert forms[k]==s['statement'][1]
    a=answer[k];z=O[k];assert a['table']==m['fixed_points']
    assert a['hit']!=a['all_unique'] and a['hit']==(z['hit']=='sat')
    assert a['some_unique']==(z['unique']=='sat')==(s['old_attack']['opposite']=='sat')
    assert all(z['erase:'+axis+':'+side]=='sat' for axis in ('True','False') for side in ('hit','unique'))
    assert a['some_unique'] and len(a['free'])==len(m['free'])-2
    stats.update(dict(original_hit=a['hit'],original_all_unique=a['all_unique'],
                      original_some_unique=a['some_unique'],mixed=a['some_unique'] and a['hit'],
                      erased_fixed_domain_opposite_witnesses=2,rows=1))
    for kind in ('free','pair'):
        for slot,w in a[kind].items():
            tag=('drop:' if kind=='free' else 'free-pair:')+slot
            assert (z[tag]=='sat')==(a['hit'] or 'hit' in w)
            stats[kind+'_total']+=1
            stats[kind+'_table_changes']+=int('table' in w)
            stats[kind+'_hit_changes']+=int('hit' in w)
            stats[kind+'_SAT_status_changes']+=int(('hit' in w) and not a['hit'])
    for target in ('table','hit'):
        results=a[target+'_cores']
        assert all(all(k in a['base'] for k in c['locks']) for c in results)
        stats[target+'_minimal_sets']+=len(results)
        stats[target+'_deletion_witnesses']+=sum(len(c['deletions']) for c in results)
    by.append(dict(original_id=s['id'],cc=s['cc'],form=k,hit=a['hit'],some_unique=a['some_unique'],
                   all_unique=a['all_unique'],erased_fixed_allowed=['hit','all_unique'],erased_unbounded_allowed=['hit']))
assert stats['mixed']==253 and stats['free_total']==1506 and stats['pair_total']==545
for k,a in sorted(answer.items()):
    print(k[:8],a['worlds'],a['table'],[c['locks'] for c in a['hit_cores']],[c['locks'] for c in a['table_cores']])
print(enc(stats))
for name,body in [('forms.json',enc(answer)),('rows.jsonl','\n'.join(map(enc,by))),('summary.json',enc(stats))]:
    if sys.argv[1:]:
        with open(name,'x') as f:print(body,file=f)
    assert Path(name).read_text()==body+'\n'
