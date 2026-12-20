"""direct replay of every emitted witness and its negative control."""
import csv,json,sys,itertools
from collections import defaultdict,Counter
from pathlib import Path
assert __debug__
def data(p):return json.loads(Path(p).read_bytes())
def table(p):return list(csv.DictReader(open(p),delimiter='\t'))
profiles=data('profiles.json');rows=table('rows.tsv');status=table('../coverage-v1/status.tsv')
sources=data('../sources.json')['rows'];scope=data('../scope.json')['rows'];docs=defaultdict(list)
forms={}; completed=Counter()
for r,s,t in zip(rows,sources,status,strict=True):
    i=r['id']; h=r['form']; assert i==s['id']==t['original_id'] and h==t['check_id'].split(':')[-1]
    assert t['status']==r['status']=='complete' and t['decision']=='retire'
    assert t['cc']=='gb' and t['family']=='kit:circle'
    assert scope[i]['scope']['doc']==r['doc'];docs[r['doc']].append(t)
    assert forms.setdefault(h,s['statement'][1]['steps'])==s['statement'][1]['steps']
    completed[h]+=1
assert completed==profiles['uses'] and len(rows)==len({r['id'] for r in rows})==138 and len(forms)==4

def concrete(steps,w):
    def send(x,b):
        for j,step in enumerate(steps):
            def holds(side):
                for t in range(len(step[side])):
                    tag=f'{side}{j}_{t}'
                    if w[tag+'_from']<=x<=w[tag+'_to']:return True
                return False
            if holds('yes'):b=1
            elif holds('no'):b=0
            elif w[f'flip{j}']:b=1-b
        return b
    return [[b for b in (0,1) if send(x,b)==b] for x in range(2)]

def bad(p):return any(len(q)!=1 for q in p)
def replay(steps,domain,p):
    v=p['values'];o=concrete(steps,v);assert p['original']==o and p['alarm']==bad(o)
    assert p['subsets']==2**len(v)
    def valid(d,claimed):
        if not d.keys()<=v.keys():return False
        w=v|d
        if any(a==v[k] for k,a in d.items()):return False
        for k,y in w.items():
            if (domain=='typed' or k.startswith('flip')) and y not in (0,1):return False
            if k.endswith('_from') and y>w[k[:-4]+'to']:return False
        return concrete(steps,w)==claimed
    n=0
    def check(c):
        d,a=c['replace'],c['points'];assert valid(d,a)
        assert not valid(d,[([] if a[0] else [0]),a[1]])
        if 'alarm' in c:assert c['alarm']==bad(a)
    for tag,answers in [*p['releases'].items(),('erase',p['erase'])]:
        for c in answers:
            check(c);n+=1
            if tag=='erase':continue
            prefix=tag.split(':')[-1];allowed={prefix} if ':' not in tag else {prefix+'_from',prefix+'_to'}
            assert c['replace'].keys()<=allowed
    for goal in ('alarm','table'):
        for cert in p[goal+'_locks']:
            keep=set(cert['keep']);assert keep==cert['drop'].keys()
            for tag,c in cert['drop'].items():
                check(c);n+=1
                assert keep&c['replace'].keys()=={tag}
                assert bad(c['points'])!=bad(o) if goal=='alarm' else c['points']!=o
    return n
checks=sum(replay(forms[h],d,p) for h,group in profiles['profiles'].items() for d,p in group.items())
assert len(docs)==60 and len({r["doc"] for r in rows if "cites" in scope[r["id"]]["scope"]})==58
if sys.argv[1:]==['docs']:
    print('source_label_sha256\tcc\tfamily\tstatus\titems\tretired\tin_progress\tnot_started\troles')
    for d,tt in sorted(docs.items()):
        assert len(d)==64 and int(d,16)>=0
        roles=Counter(t['category']+'/'+t['role'] for t in tt)
        print(d,'gb','kit:circle','complete',len(tt),len(tt),0,0,','.join(k+':'+str(n) for k,n in sorted(roles.items())),sep='\t')
else:
    assert not sys.argv[1:];print(f'OK: 138 IDs; {len(docs)} source labels; {checks} witness records replayed; {checks} altered tables rejected')
