"""Conditional DE/EU inventory only."""
import sys,json,gzip,collections as C,itertools as I
from pathlib import Path as P
sys.path.insert(0,'../tools')
from bundle_join1 import plan,Batch,wire,H
assert __debug__ and sys.argv[1:] in [['predict'],['check'],['stage']]
mode=sys.argv[1]
def store(path,data):
    if mode in ('predict','stage'):
        with open(path,'xb') as f:f.write(data)
    else:assert P(path).read_bytes()==data,path

def read():
    r={x['id']:x for x in json.load(gzip.open('sources.json.gz'))['rows'] if x['second']}
    receipts={x['original_id']:x for x in map(json.loads,open('receipts.jsonl'))}
    rows=list(map(json.loads,open('pairing.jsonl')))
    assert sorted(r)==sorted(i for p in rows for i in p['ids']) and len(r)==42
    src={};bodies=set()
    for p in rows:
        ids=p['ids'];right=r[ids[0]]['second'];key=right['prov_id']
        assert key not in src and all(r[i]['second']==right for i in ids)
        body,={receipts[i]['record_id'] for i in ids};assert body not in bodies
        bodies.add(body);assert all(receipts[i]['body_count']==len(ids) for i in ids)
        src[key]=dict(ids=ids,sha=right['sha'],end=r[ids[0]]['rules']['rows'][1][1])
    return src

def run():
    src=read();db=Batch();res=[]
    for key in ('end','sha'):
        pool=C.defaultdict(list)
        for k,v in src.items():pool[v[key]].append(k)
        for split in [False,True]:
            total=tears=0
            for marker,ks in sorted(pool.items()):
                labels=sorted(ks,key=lambda k:(len(src[k]['ids']),k))
                weights=[len(src[k]['ids']) for k in labels];ids=[i for k in labels for i in src[k]['ids']]
                a=plan(db,f'{key}:{marker}:{split}',weights,split)
                total+=len(a['pins']);tears+=int(a['torn'] is not None)
                res.append(dict(profile=key,mark=marker,labels=labels,ids=ids,plan=a))
            print(key,'split' if split else 'coherent','classes',len(pool),'pin minimum',total,'torn possible',tears)
    stream=db.data.encode();store('bundles.smt2',stream)
    store('bundles.json',wire(res)+b'\n');store('bundles.cache',wire(list(db.db.items()))+b'\n')
    expected=[v['expect'] for v in db.db.values()]
    print(H(stream),sum(len(v['users']) for v in db.db.values()),'requests',len(expected),'unique',C.Counter(expected))
    if mode=='check':assert P('bundles.out').read_text()==''.join(x+'\n' for x in expected)
run()
