"""structural search in one group; no solver calls."""
from pathlib import Path as P
import hashlib,json,sys,itertools,os,collections,gzip,math
from fractions import Fraction
if not __debug__:raise RuntimeError('requires assertions')
home=P.cwd();G=home.parent.name;repair=P('../../../../repair').resolve()
H=lambda b:hashlib.sha256(b).hexdigest()
enc=lambda a:json.dumps(a,sort_keys=True,separators=(',',':')).encode()
def guard(create=False):
    assert G=='z3-single-mixed-unk-2eebc00d8dc7' and home.name=='reuse-v1'
    if create:assert P('../../../LOCKS/'+G+'.lock').read_bytes()==b'proofimp-z3-20261217-0640 2026-12-17T07:05:15Z\n'
    assert H(P('../manifest.jsonl').read_bytes())=='75646bfeaded7eb9c4708160e3bb4f75bbcf45adcc9cef2524f322fb83f38fbc'
    assert H(P('../item-review-v1/SHA256SUMS').read_bytes())=='45006ed33bb967e105394abf3bcca8c9929cf9f8c7c4223160568647a8fd0adb'
guard()
sys.path.insert(0,str(repair));os.chdir(repair);import direct6 as d;os.chdir(home)
COMM={'and','or','+','*','=','distinct','atleast2'}
ORDERED={'-','mod','div','=>','not','<','<=','>','>=','ite'}
def key(t,names,holes):
    if isinstance(t,str):return ('v',names[t])
    if type(t)==bool:return ('b',int(t))
    if isinstance(t,Fraction):
        assert t.denominator==1
        return ('n',) if holes else ('n',str(t.numerator))
    op,*args=t;assert op in COMM|ORDERED
    xs=[key(a,names,holes) for a in args]
    return ('op',op,*sorted(xs)) if op in COMM else ('op',op,*xs)

def canon(t,D,holes):
    # Invariant partitions before permutation search; no loss of ties.
    colors={x:D[x] for x in D}
    while D:
        marks={x:(colors[x],key(t,dict(colors,**{x:'self'}),holes)) for x in D}
        rank={v:str(i) for i,v in enumerate(sorted(set(marks.values())))}
        nc={x:rank[marks[x]] for x in D}
        split=len(set(nc.values()))>len(set(colors.values()));colors=nc
        if not split:break
    blocks=[[x for x in sorted(D) if colors[x]==c] for c in sorted(set(colors.values()))]
    trials=math.prod(math.factorial(len(g)) for g in blocks);assert trials<=720,trials
    orderings=itertools.product(*(itertools.permutations(g) for g in blocks))
    def rep(order):
        names=sum(order,()); return (tuple(D[x] for x in names),key(t,{x:i for i,x in enumerate(names)},holes)),names
    return min(map(rep,orderings)),trials

def perturb(t,rename):
    if type(t)==str:return rename[t]
    if type(t)!=tuple:return t
    op,*args=t
    if op in COMM:args.reverse()
    return (op,*(perturb(a,rename) for a in args))

def controls():
    N=Fraction; D={'x':'Int','y':'Int'};left=('<','x','y');right=('<','y','x')
    a=('and',left,('<','x',N(0))); b=('and',right,('<','x',N(0)))
    f=lambda t,D=D,h=False:canon(t,D,h)[0][0]
    assert f(a)!=f(b) and f(('and',left,left))!=f(('and',left,right))
    assert f(('=>','x','y'),{'x':'Bool','y':'Bool'})!=f(('and','x','y'),{'x':'Bool','y':'Bool'})
    assert f(('<',N(0),N(1)),{})!=f(('<',N(1),N(0)),{})
    assert f(('=',N(1),N(1)),{})!=f(('=',True,True),{})
    assert f(a)!=f(('and',left,('<','x',N(3)))) and f(a,h=True)==f(('and',left,('<','x',N(3))),h=True)
    assert f(a)==f(('and',('<','y',N(0)),right))

def scan():
    controls();ids=json.load(open('../ids.json'));assert len(set(ids))==227
    rows=list(map(json.loads,gzip.open('../sources.jsonl.gz')));assert [s['id'] for s in rows]==ids
    ms=list(map(json.loads,open('../manifest.jsonl')));index=collections.defaultdict(list);records={};trials=[]
    for s,m in zip(rows,ms,strict=True):
        i=s['id'];e=json.loads(s['evidence']);o=e['op'];assert i==m['original_id'] and 'direct6:'+i in m['change']
        mode='unique' if o=='fixed' else 'unsat' if o in {'cycle','diff','sat','empty'} else 'sat'
        keys={'text':s['statement'],'alpha':[],'schema':[]};renames=[]
        for q in e['attacks']:
            t,D=d.parse(s['family'],q['smt'],'');rename={x:'tmp'+str(j) for j,x in enumerate(reversed(sorted(D)))}
            mirror=perturb(t,rename);E={rename[x]:D[x] for x in D}
            for k in ['alpha','schema']:
                (z,names),n=canon(t,D,k=='schema');trials.append(n)
                assert canon(mirror,E,k=='schema')[0][0]==z
                keys[k].append(z)
                if k=='alpha':renames.append(names)
        assert len(keys['alpha'])==(1+int(o=='fixed' and e['attacks'][0]['status']=='sat'))
        records[i]=dict(id=i,op=o,typ=e['typ'],mode=mode,signal=e['answer'],statuses=m['official_unchanged']['query'],
            prior='direct6:'+i,names=renames,keys={k:H(enc(v)) for k,v in keys.items()})
        for k,h in records[i]['keys'].items():index[k,h].append(i)
    stats={}
    for k in ['text','alpha','schema']:
        groups=[v for (a,h),v in index.items() if a==k];clusters=[v for v in groups if len(v)>1]
        def diff(v,key):return len({str(records[i][key]) for i in v})>1
        stats[k]=dict(classes=len(groups),multi=len(clusters),members=sum(map(len,clusters)),
             cross_op=sum(diff(v,'op') for v in clusters),cross_type=sum(diff(v,'typ') for v in clusters),
             different_signals=sum(diff(v,'signal') for v in clusters),different_mode=sum(diff(v,'mode') for v in clusters))
        if k=='alpha':
            for v in clusters:
                assert not diff(v,'statuses') and (diff(v,'mode') or not diff(v,'signal'))
        for v in groups:
            for i in v:records[i][k+'_peers']=[j for j in v if i!=j]
    for r in records.values():
        assert set(r['text_peers'])<=set(r['alpha_peers'])<=set(r['schema_peers'])
    print(stats,'max permutations',max(trials),'queries',len(trials)//2)
    assert len(trials)==460
    return b''.join(enc(a)+b'\n' for a in records.values())
if __name__=='__main__':
    assert sys.argv[1:] in ([],['--test'],['--create']);b=scan();print(len(b),H(b))
    p=P('matches.jsonl')
    if sys.argv[1:]==['--create']:
        guard(True);tmp=P('matches.jsonl.new')
        with tmp.open('xb') as f:f.write(b)
        assert tmp.read_bytes()==b;guard(True);os.link(tmp,p);tmp.unlink()
    if sys.argv[1:]!=['--test']:assert p.read_bytes()==b
