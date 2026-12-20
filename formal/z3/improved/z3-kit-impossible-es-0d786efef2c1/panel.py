"""comparison partitions, conditional on the supplied inventory."""
import json,gzip,itertools as I,sys,datetime as dt
from collections import Counter,defaultdict
from pathlib import Path as P
sys.path.insert(0,'../tools')
from daypanel1 import solve, Batch, H, wire,meet
assert __debug__ and sys.argv[1:] in [['predict'],['stage'],['check']]
mode=sys.argv[1]
def put(path,b):
    if mode=='predict':
        with open(path,'xb') as f:f.write(b)
    else:assert P(path).read_bytes()==b,path

def intake():
    rows=json.load(gzip.open('sources.json.gz'))['rows'];ns={};ids=defaultdict(list)
    assert not any(r['unit']=='table row' for r in rows)
    for r in rows:
        if not r['second']:continue
        a,b=r['doc'],r['second'];key=b['prov_id'];u=r['unit']
        assert (a['cc'],b['cc'],b['lang'])==('es','eu','en') and b['start']<b['end']
        x,d=r['rules']['rows'][0][0],r['rules']['rows'][1][1]
        assert 0<d<x and dt.date.fromordinal(x)==dt.date(2026,12,16)
        assert r['domain']==[0,x+1] and r['rules']=={'rows':[[x,x],[0,d]]}
        assert r['worked']==[[0,True],[x,True]] and r['twin']==dict(x=x,rules=dict(rows=[[x,x],[0,x]]))
        assert ns.setdefault(key,(u,b,d))==(u,b,d)
        ids[key].append(r['id'])
    assert len(ns)==25 and sum(map(len,ids.values()))==51
    return ns,ids,x

def substitutions(db):
    ns,ids,x=intake();plan={};ordered=sorted(ns);hist=Counter()
    for i in ordered:
        u,p,d=ns[i];swaps=[]
        for j in ordered:
            v,q,e=ns[j];digest=p['sha']==q['sha'];sameaddr=digest and (p['start'],p['end'])==(q['start'],q['end'])
            assert not sameaddr or e==d
            # Re-label the endpoint with another candidate's tag and value.
            # Test inventory identity only. Twin data is fixed independently.
            assert all(meet(0,x+1,x,x,0,t) is None for t in (d,e))
            assert meet(0,x+1,x,x,0,x)==(x,x)
            kind='control' if i==j else 'same_span' if sameaddr else 'same_sha' if digest else 'same_end' if d==e else 'other_end'
            hist[kind]+=1;swaps.append([j,kind,d==e,u==v])
        plan[i]=dict(ids=sorted(ids[i]),ordinal=d,day=str(dt.date.fromordinal(d)),unit=u,swaps=swaps)
    print('ordered substitutions:',dict(hist))
    def partition(key):
        groups=defaultdict(list)
        for i in ordered:groups[key(*ns[i])].append(ns[i][2])
        return sorted(sorted(v) for v in groups.values())
    panels={}
    for name,key in [('digest',lambda u,b,d:b['sha']),('unit',lambda u,b,d:u),('all',lambda *a:0)]:
        groups=partition(key)
        for k in [1,2]:
            t=name+':'+str(k);r=solve(db,t,groups,k)
            r['groups']=groups;r['dates']=[str(dt.date.fromordinal(y)) for y in r['panel']]
            print(t,r['distinct_pairs'],'distinct comparisons; minimum',r['minimum'])
            panels[t]=r
    # All table entries are computed from supplied ordinals, not recovered from observed labels.
    assert hist['same_sha']>0 and hist['same_span']>0
    assert len(panels['digest:1']['groups'])==18
    return dict(inventory=plan,hist=hist,panels=panels)

def controls(db):
    # Exhaust all subsets of available days independently, including first day and last.
    small=[[[0,1]],[[0,2,5],[1,4,6]],[[1,2,2,4],[0,5]],[[0,3,6],[1,3,5],[3]]]
    out=[]
    for j,g in enumerate(small):
        for k in (1,2):
            p=solve(db,f'grid{j}:{k}',g,k);m=max(map(max,g));cuts={t for s in g for t in I.combinations(sorted(set(s)),2)}
            opt=next((len(a) for n in range(m+2) for a in I.combinations(range(m+1),n)
                      if all(sum((z<=x)!=(z<=y) for z in a)>=k for x,y in cuts)),None)
            assert p.get('minimum')==opt
            out.append([g,p]);
    return out

db=Batch();record=substitutions(db);record['synthetic']=controls(db)
smt=db.data.encode();put('days.smt2',smt)
expected=''.join(t['expect']+'\n' for t in db.db.values()).encode()
record.update(formula_sha=H(smt),memo=list(db.db.items()),expected_sha=H(expected))
put('days.json',wire(record)+b'\n')
if mode!='predict':assert P('days.out').read_bytes()==expected
print(mode,sum(len(t['users']) for t in db.db.values()),'requests',len(db.db),'unique',Counter(expected.decode().split()))
