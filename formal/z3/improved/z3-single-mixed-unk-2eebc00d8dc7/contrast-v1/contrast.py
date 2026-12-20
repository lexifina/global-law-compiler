"""automated channel contrast; not an independent law reading."""
import gzip,hashlib,os,json,sys,collections,io
from pathlib import Path as P
from functools import lru_cache
import field
if not __debug__:raise RuntimeError('assertions required')
home=P.cwd();repair=P('../../../../repair').resolve();sys.path.insert(0,str(repair))
os.chdir(repair);import direct6 as d;os.chdir(home)
def H(b):return hashlib.sha256(b).hexdigest()
def enc(a):return json.dumps(a,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def key(a):return H(enc(a))
G='z3-single-mixed-unk-2eebc00d8dc7'
LOCK='proofimp-z3-20261217-0640 2026-12-17T06:54:14Z\n'
def guard(write=False):
    assert home.name=='contrast-v1' and home.parent.name==G
    if write:assert P('../../../LOCKS/'+G+'.lock').read_text()==LOCK
    assert H(P('../manifest.jsonl').read_bytes())=='75646bfeaded7eb9c4708160e3bb4f75bbcf45adcc9cef2524f322fb83f38fbc'

@lru_cache(None)
def printed(o,s):
    # No evidence, recorded status, labels, tuple or ids. Reverse conjunct order as a robustness check.
    bits=[]
    for q in json.loads(s):
        t,D=d.parse('single:'+o,q,''); rev=('and',*reversed(d.parts(t)))
        sat,_,w,_=d.reduce6(rev,D)
        assert type(sat) is bool
        if sat: assert d.calc6(t,w) is True
        bits.append(sat)
    if o=='fixed':
        assert len(bits)==1+int(bits[0]);return bits!=[True,False]
    b,=bits
    return not b if o in ('diff','cycle','sat','empty') else b

def prepare():
    guard()
    ids=json.load(open('../ids.json'))
    assert H(('\n'.join(ids)+'\n').encode())=='2eebc00d8dc79d5089f94136e8dc5380b8947e38f7f683c31bca0e51e06b9139'
    def byid(xs,k='id'):
        a=list(map(json.loads,xs)); assert [x[k] for x in a]==ids
        return {x[k]:x for x in a}
    src=byid(gzip.open('../sources.jsonl.gz'));cards=byid(gzip.open('../cards.jsonl.gz'))
    mf=byid(open('../manifest.jsonl'),'original_id');e={i:json.loads(s['evidence']) for i,s in src.items()}
    decks=[{},{}];labels={};cases={};binding={}
    for i,x in e.items():
        o=x['op'];r=x['rows'];b=x['answer'];j=cards[i]['swap']['to'];m=mf[i]
        assert m['Q_before']==m['Q_after']==0 and m['new_id'] is None and m['status']=='retired_plain'
        assert m['review']['decision']=='block' and len(m['review']['angles'])==5
        assert set(m['L_matrix'])=={'L%03d'%k for k in range(1,20)}
        assert x['typ']==e[j]['typ'] and o==e[j]['op'] and e[j]['answer'] is not b
        assert cards[i]['signal'] is b and field.answer(o,r) is b
        p,twin=field.one(o,r);assert r!=twin and field.answer(o,twin) is not b
        cases[i]=dict(id=i,op=o,typ=x['typ'],benchmark=x['stored'] is not None,partition=p,swap=j,results={})
        # (typed, printed, declared); inverted decision alone should alarm both.
        trials={'base':(r,i,b),'tuple':(twin,i,b),'formula':(r,j,b),'decision':(r,i,not b),
                'paired':(e[j]['rows'],j,not b)}
        # A harder control: a distinct statement of the same type and polarity.
        silent=next((l for l,y in e.items() if y['typ']==x['typ'] and y['answer'] is b and
                   y['rows']!=r and src[l]['statement']!=src[i]['statement']),None)
        cases[i]['same_signal']=silent
        if silent:trials['silent']=(r,silent,b)
        assert key(src[i])==m['source_sha256'] and key(cards[i])==m['card_sha256']
        for mode,(rows,k,claim) in trials.items():
            token=key([G,i,mode]); assert token not in labels
            labels[token]=(i,mode,claim)
            decks[0][token]=(o,rows);decks[1][token]=(o,src[k]['statement'])
            # Check the raw source bundle against the immutable per-row commitment.
            # paired uses its OWN clean source identity, not the original identity.
            ref=k if mode=='paired' else i
            delivered=dict(src[ref],statement=src[k]['statement'])
            binding[token]=key(delivered)==mf[ref]['source_sha256']
    return decks,labels,cases,binding

def predict(deck,fn):
    return {k:fn(*v) for k,v in sorted(deck.items())}

def judge(cases,labels,pred,binding):
    target={'silent':'00','base':'00','paired':'00','formula':'01','tuple':'10','decision':'11'}
    scores=collections.defaultdict(collections.Counter)
    for token,(i,mode,b) in labels.items():
        case=cases[i];z=[p[token] for p in pred];assert all(type(x)is bool for x in z)
        alarm=''.join(str(int(v!=b)) for v in z)
        case['results'][mode]=dict(token=token,declared=b,typed=z[0],printed=z[1],alarms=alarm,source_statement_ok=binding[token])
        assert binding[token]==(mode not in ('formula','silent'))
        scores[('benchmark' if case['benchmark'] else 'control')+':'+mode][alarm]+=1
        assert alarm==target[mode],(i,mode,b,z)
    assert len(cases)==227 and len(labels)==1346 and sum(x['benchmark'] for x in cases.values())==143
    return scores

def artifact():
    decks,labels,cases,binding=prepare();field.decide.cache_clear()
    pred=[predict(decks[0],field.answer),predict(decks[1],printed)]
    frozen=list(map(key,pred))
    scores=judge(cases,labels,pred,binding);assert frozen==list(map(key,pred))
    summary=dict(scores=scores,inputs=list(map(key,decks)),truth=key(labels),outputs=frozen,
        unary=collections.Counter(x['partition']['domain'] for x in cases.values()),
        optional=sum('optional_presence' in x['partition'] for x in cases.values()),
        types=collections.Counter(x['typ'] for x in cases.values()),operations=collections.Counter(x['op'] for x in cases.values()))
    print(dict(scores));print('optional',summary['optional'],summary['unary']);print('typed, printed',field.decide.cache_info(),printed.cache_info())
    f=io.BytesIO()
    with gzip.GzipFile(mode='wb',fileobj=f,mtime=0) as w:
        for x in cases.values():w.write(enc(x)+b'\n')
    return {'cases.jsonl.gz':f.getvalue(),'scores.json':enc(summary)+b'\n'}

if __name__=='__main__':
    out=artifact()
    for name,b in out.items():
        if sys.argv[1:]==['--create']:
            guard(True)
            with open(name+'.new','xb') as f:f.write(b)
            guard(True);os.link(name+'.new',name);os.unlink(name+'.new')
        elif len(sys.argv)==1:assert P(name).read_bytes()==b,name
        else:assert sys.argv[1:]==['--test']
        print(name,H(b))
