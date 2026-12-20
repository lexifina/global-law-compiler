"""Direct receipt enumeration; no generator imports."""
import collections as C, json,gzip,sys,itertools as I,math
assert __debug__
rows={x['id']:x for x in json.load(gzip.open('sources.json.gz'))['rows'] if x['second']}
records={x['original_id']:x['record_id'] for x in map(json.loads,open('receipts.jsonl'))}
coverage=C.defaultdict(list);total=C.Counter()
def right(i):return rows[i]['second']['prov_id']
print('profile mark split choices plans minimum minimum_plans coherent_pins_fail_split'.replace(' ','\t'))
coherent={}
for x in json.load(open('bundles.json')):
    ids=x['ids'];labels=x['labels'];a=x['plan'];reg=x['profile'];split=a['split'];mark=x['mark']
    def field(i):return rows[i]['second']['sha'] if reg=='sha' else rows[i]['rules']['rows'][1][1]
    assert sorted(ids)==sorted(i for i in rows if field(i)==mark)
    coverage[reg,split]+=ids
    orig=tuple(map(right,ids));n=len(orig);assert 0<n<=8
    assert set(labels)==set(orig) and a['multiplicities']==[orig.count(l) for l in labels]
    def valid(t):return split or len(set(zip(map(records.get,ids),t)))==len(set(map(records.get,ids)))
    opts={t for t in set(I.permutations(orig)) if valid(t)};assert orig in opts
    if split:assert len(opts)==math.factorial(n)//math.prod(math.factorial(w) for w in C.Counter(orig).values())
    mask=lambda indices:sum(1<<i for i in set(indices))
    diff={t:mask(i for i in range(n) if orig[i]!=t[i]) for t in opts if t!=orig}
    lost=set(diff.values());plans=[p for p in range(1<<n) if all(p&b for b in lost)]
    minimum=min(p.bit_count() for p in plans);best=[p for p in plans if p.bit_count()==minimum]
    assert mask(a['pins']) in best and len(a['pins'])==minimum
    def decode(t):return tuple(labels[b] for b in t)
    assert sorted(w['remove'] for w in a['critical'])==a['pins']
    for w in a['critical']:
        i=w['remove'];j=w['exchange'];d=diff[decode(w['right'])];assert d&mask(a['pins'])==1<<i
        assert d&(1<<i) and d&(1<<j)
    torn=[t for t in opts if len(set(zip(map(records.get,ids),t)))>len(set(map(records.get,ids)))]
    assert bool(torn)==(a['torn'] is not None)
    if torn:assert decode(a['torn']) in torn
    if not split:coherent[reg,mark]=(ids,mask(a['pins']))
    seq,pm=coherent[reg,mark];assert ids==seq
    missed=sum(not (b&pm) for b in diff.values())
    if not split:assert not missed
    total['configs']+=1;total['inspected']+=len(opts);total['critical']+=minimum;total['hidden']+=missed
    print(reg,mark,int(split),len(opts),len(plans),minimum,len(best),missed,sep='\t')
assert len(coverage)==4 and all(sorted(rows)==sorted(v) for v in coverage.values());print(dict(total),file=sys.stderr)
