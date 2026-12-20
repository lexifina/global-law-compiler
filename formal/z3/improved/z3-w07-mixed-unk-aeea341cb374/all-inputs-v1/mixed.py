"""proofimp-z3-20261217-1140
Read-only replay of closed v3 decisions as in gate-sweep1. No admission, no producer scores.
"""
import collections,os,sys,json,gzip,subprocess
from pathlib import Path as P
sys.path.insert(0,str(P('../../tools').resolve()))
from sequence_equiv1 import H,lift,enc
assert __debug__
base=P.cwd();std=(base/'../../../../standard').resolve()
mode,=sys.argv[1:];assert mode in ['record','check']
raw=P('../ids').read_bytes();ids=raw.decode().splitlines()
assert H(raw)=='aeea341cb374bd864787ad0819cda9e0d8bcd2da8770ac10668e6df1cb2c091f'
assert H(P('../manifest.jsonl').read_bytes())=='511fb5864e427eae509a3f4f92bea27f242e5b2fba168abd8f22836efd2c4c90'
assert len(ids)==len(set(ids))==78
windows={i.split(':')[2] for i in ids};assert len(windows)==13
assert set(ids)=={f'w07:{f}:{k}:{t}' for f in ['next','distinct'] for k in windows for t in ['clean','held','one_change']}
def read(fn):return list(map(json.loads,P(fn).read_bytes().splitlines()))
def index(rows,col='id'):
    assert [r[col] for r in rows]==ids
    return dict(zip(ids,rows,strict=True))
active=subprocess.check_output([sys.executable,'-B',std/'lookup.py'],input=raw)
assert active==P('../official.jsonl').read_bytes()
live=index(read('../official.jsonl'))
# Frozen scoring functions validate whole partitions internally, then project to the assigned IDs only.
def frozen():
    sys.path.insert(0,str(std));os.chdir(std)
    try:
        import score
        rows={}
        for r in score.legacy():
            assert r['id'] not in rows
            r['receipt']=None;rows[r['id']]=r
        score.route(rows)
        return {i:rows[i] for i in ids}
    finally:os.chdir(base)
replay=frozen();assert enc(replay)==enc(live)
manifest=index(read('../manifest.jsonl'),'original_id');plain=index(read('../plain.jsonl'))
src=index(json.load(gzip.open('../sources.json.gz'))['rows'])
certs={}
for p,a in zip(read('predictions.jsonl'),read('cache.jsonl'),strict=True):
    assert p['key']==a['key'] and p['predict']==a['answer']
    if p['case']=='disagreement':
        assert a['answer']=='unsat'
        for i in p['users']:
            assert i not in certs
            certs[i]=p
assert set(certs)==set(ids)
def match(i,q,m,s,p,c):
    _,f,k,label=i.split(':');fam='w07:'+f
    assert q['family']==fam and enc(q)==enc(replay[i])==enc(s['quality'])
    assert i==q['id']==s['id']==s['row']['id']==s['route']['id']==m['original_id']==p['id']
    assert q['kind']=='z3' and s['cc']=='UNK' and q['version']==m['quality_version']=='v3'
    assert q['failed'] and 'L014' in q['remaining'] and q['strength']=={'distinct':'plain','next':'unverified'}[f] and q['diagnostic']=='plain'
    assert q['excellent'] is False and q['q']==0 and m['new_id'] is None and m['status']=='retired_plain'
    assert m['original_codes']==q['original'] and m['evidence']==q['evidence'] and enc(m['points'])==enc(q['points'])
    assert enc(m['gates'])==enc({k:q[k] for k in ('verified','failed','strength','remaining')})
    for t in ['before','after']:
        assert enc(m['Q_'+t])==enc(q['q']) and m['excellent_'+t] is q['excellent']
    assert m['change'] and m['why'] and m['diagnostic']=='plain.jsonl#'+i
    rule,n,v,a=lift(s)
    assert rule==c['family']==f and c['n']==n and i in c['users'] and c['key']==certs[i]['key']
    assert p['anchor']==a and p['values']==v and q['query']==[p['query']]==[s['route']['query']]
    assert (p['query']=='sat')==(label=='clean')
    return dict(id=i,family=f,window=k,control=label,status='complete',decision=m['status'],strength=q['strength'],v3=q['q'],vetoes=q['failed'],
                evidence=q['evidence'],query=p['query'],arity=n,equivalence=c['key'],statement=s['route']['statement_sha'])
attacks=collections.Counter();out=[]
for i in ids:
    _,f,k,t=i.split(':');other='next' if f=='distinct' else 'distinct'
    swap=f'w07:{other}:{k}:{t}';alt=f'w07:{f}:{k}:'+('held' if t=='clean' else 'clean')
    args=dict(q=live[i],m=manifest[i],s=src[i],p=plain[i],c=certs[i]);out.append(match(i,**args))
    for a,x in [('family',{'q':dict(live[i],family='w07:'+other)}),('certificate',{'c':certs[swap]}),
                ('control',{'p':dict(plain[alt],id=i)}),('score',{'q':dict(live[i],q=80)}),
                ('vetoes',{'m':dict(manifest[i],gates=dict(manifest[i]['gates'],remaining=[]))}),
                ('statement',{'s':dict(src[i],row=dict(src[i]['row'],statement=src[swap]['row']['statement']))})]:
        try:match(i,**(args|x))
        except AssertionError:attacks[a]+=1
        else:raise RuntimeError((i,a))
assert len(attacks)==6 and set(attacks.values())=={78}
b=b''.join(map(enc,out))
if mode=='record':
    with open('status.jsonl','xb') as dst:dst.write(b)
assert P('status.jsonl').read_bytes()==b
print('official v3 frozen replay == live == archived',len(out),'exact; families',dict(collections.Counter(r['family'] for r in out)),'negative controls rejected',dict(attacks))
