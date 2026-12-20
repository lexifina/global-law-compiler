"""Strict, small, integer-only language. No inference of missing endpoints."""
import json, hashlib, re
from fractions import Fraction
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
VERSION = '1.0.0'


def require(condition, why):
    if not condition:
        raise ValueError(why)


def keys(o, spec):
    require(type(o) is dict and set(o) == set(spec.split()), 'expected exactly '+spec)


def text(s):
    require(type(s) is str and s.strip() and len(s) <= 4096, 'missing/long text')
    return s


def integer(i):
    require(type(i) is int and abs(i) < 10**30, 'need integer ticks under 10^30')
    return i


def seq(s, minimum=1, maximum=128):
    require(type(s) is list and minimum <= len(s) <= maximum, f'expected {minimum}..{maximum} items')
    return s


def interval(a):
    l,h = seq(a,2,2)
    require(integer(l) <= integer(h), 'empty interval')
    return a


def doc(d):
    keys(d,'part unit act_id prov_id lang cc file start end sha')
    for k in set(d)-{'start','end'}:
        text(d[k])
    require(0 <= integer(d['start']) < integer(d['end']) and re.fullmatch('[a-f0-9]{64}',d['sha']), 'bad offsets or sha256')
    return d


def pair(link):
    return doc(link['doc']), doc(link['second'])


def _data(row,unit):
    require(not row.get('flags') and not row.get('reasons'), 'flagged fact; review first')
    text(unit)
    d = row['data']
    if isinstance(d,str): d = loads(d)
    require(row['kind'] in ('limit','number') and d['unit']==unit, 'kind or unit mismatch')
    return d


def number(fact,unit,scale=1,field='value'):
    s = _data(fact,unit)[field]
    require(integer(scale)>0 and type(s) is str and len(s)<128 and
            re.fullmatch(r'-?\d+(?:\.\d+|/[1-9]\d*)?',s), 'ambiguous value/scale')
    n = Fraction(s)*scale
    require(n.denominator==1,'increase scale; rounding forbidden')
    return integer(n.numerator)


def limit(fact,unit,domain,scale=1):
    a,b = interval(domain)
    require(fact['kind']=='limit','expected a limit')
    op = _data(fact,unit)['op']
    v = number(fact,unit,scale)
    require(op in ('le','lt','ge','gt','range'), 'not a numeric comparison')
    if op=='range':
        data=_data(fact,unit)
        lo,hi=data.get('lower_closed'),data.get('upper_closed')
        require(type(lo) is bool and type(hi) is bool,'range closure unknown')
        a,b = max(a,v+int(not lo)), min(b,number(fact,unit,scale,'upper')-int(not hi))
    else:
        side='upper_closed' if op[0]=='l' else 'lower_closed'
        require(_data(fact,unit).get(side) is (op[1]=='e'),'inconsistent endpoint')
        if op[0]=='l': b = min(b,v-(op=='lt'))
        else: a = max(a,v+(op=='gt'))
    return interval([a,b])


def bridge(request):
    """Convert reviewed kit rows. No file paths dereferenced or expressions parsed."""
    if 'link' in request:
        keys(request,'link'); a,b=pair(request['link']); return dict(doc=a,second=b)
    clip='domain' in request
    keys(request,'fact unit scale'+(' domain' if clip else ''))
    f=request['fact']; unit=request['unit']; scale=request['scale']
    span=interval([f['start'],f['end']])
    require(0<=span[0]<span[1],'bad fact offsets')
    out=dict(doc=doc(f['doc']),chars=span,unit=unit,scale=scale)
    if clip: out['interval']=limit(f,unit,request['domain'],scale)
    else: out['ticks']=number(f,unit,scale)
    return out


def validate(t,r):
    if t in ('bands','impossible'):
        keys(r,'rows')
        for i in seq(r['rows']): interval(i)
    elif t in ('limits','countries'):
        keys(r,'a b mode')
        require(r['mode'] in (('either','a_only','b_only') if t=='limits' else ('both','neither','same')), 'mode')
        for side in ('a','b'):
            for i in seq(r[side]): interval(i)
    elif t=='outcomes':
        keys(r,'order rows')
        order = seq(r['order'],0,4)
        require(len(set(order))==len(order) and set(order)<=set('higher later special express'.split()),'priority order')
        for row in seq(r['rows'],2,32):
            keys(row,'when answer rank'); interval(row['when']); text(row['answer'])
            for n in seq(row['rank'],len(order),len(order)): integer(n)
    elif t=='clocks':
        keys(r,'a b')
        for c in r.values():
            keys(c,'start period amount include_first excluded_hours')
            integer(c['start'])
            require(c['period'] in ('day','hour') and type(c['include_first']) is bool and
                    integer(c['amount'])>0 and integer(c['excluded_hours'])>=0,'clock')
            if c['period']=='hour': require(not c['include_first'],'elapsed hours require include_first=false')
    elif t=='power':
        keys(r,'acts grants')
        for k in r:
            for e in seq(r[k],1,32):
                keys(e,'actor when'); text(e['actor']); interval(e['when'])
    elif t=='circle':
        keys(r,'steps')
        for e in seq(r['steps'],1,32):
            keys(e,'yes no otherwise'); require(e['otherwise'] in ('copy','invert'),'return step')
            for k in ('yes','no'):
                for i in seq(e[k],0,32): interval(i)
            for a,b in e['yes']:
                require(all(d<a or c>b for c,d in e['no']),'conflicting external facts')
    elif t=='chain':
        keys(r,'entries nodes')
        nodes = r['nodes']
        require(type(nodes) is dict and 1 <= len(nodes)<=40,'node count')
        for k,v in nodes.items():
            require(text(k) not in ('live','dead','unknown') and
                    (text(v) in nodes or v in ('live','dead','unknown')), 'declare every target explicitly')
        for e in seq(r['entries'],1,32):
            keys(e,'when to'); interval(e['when']); require(e['to'] in nodes,'undeclared entry')
    else: raise ValueError('unknown template')


def canonical(o):
    return json.dumps(o,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False)


def digest(o):
    return hashlib.sha256(canonical(o).encode()).hexdigest()


def loads(s):
    def unique(pairs):
        d = dict(pairs); require(len(d)==len(pairs),'duplicate key'); return d
    return json.loads(s,object_pairs_hook=unique)


def check(q):
    keys(q,'doc second law edition unit scope hit template domain rules decided twin')
    doc(q['doc'])
    if q['second'] is not None: doc(q['second'])
    for k in ('law','edition','unit','scope','hit'): text(q[k])
    l,h = interval(q['domain'])
    t = q['template']; validate(t,q['rules'])
    if t=='countries': require(q['second'] and q['doc']['cc'].strip().casefold()!=q['second']['cc'].strip().casefold(),'two jurisdictions required')
    if t=='clocks': require(q['unit']=='hour','clock axis must be hour')
    seen = set()
    for d in seq(q['decided'],2):
        keys(d,'x hit basis'); text(d['basis'])
        require(type(d['hit']) is bool and l<=integer(d['x'])<=h and d['x'] not in seen,'bad/duplicate control')
        seen.add(d['x'])
    w = q['twin']; keys(w,'rules x'); validate(t,w['rules'])
    require(l<=integer(w['x'])<=h and w['rules']!=q['rules'],'invalid twin')
    if 'mode' in q['rules']:
        require(w['rules']['mode']==q['rules']['mode'],'twin changed hit criterion')
    if t=='chain':
        for r in (q['rules'],w['rules']):
            p=l
            for a,b in sorted(e['when'] for e in r['entries']):
                require(a==p,'entries must partition domain'); p=b+1
            require(p==h+1,'entries must cover domain')


def engine():
    return digest({s:hashlib.sha256((ROOT/s).read_bytes()).hexdigest() for s in
                   ('__init__.py','__main__.py','schema.py','solver.py','replay.py','Core.lean','proof.py','requirements.txt')})


def seal(q,kind,statements=None):
    stamp=datetime.now(timezone.utc).isoformat()
    rec=dict(version=VERSION,kind=kind,engine=engine(),question=q)
    if kind=='lean': rec['statements']=statements
    return {**rec,'id':digest(rec),'locked_at':stamp,'receipt':digest([stamp,rec])}


def verify(o,kind,pin=None):
    keys(o,'version kind engine question id locked_at receipt'+(' statements' if kind=='lean' else ''))
    rec={k:v for k,v in o.items() if k not in ('id','locked_at','receipt')}
    require(o['engine']==engine() and o['version']==VERSION and o['kind']==kind,'wrong library version or lock type')
    require(o['id']==digest(rec) and o['receipt']==digest([o['locked_at'],rec]),'changed lock')
    require(pin is None or pin==o['receipt'],'not the pinned receipt')
    return loads(canonical(o['question']))


def lock(q):
    q=loads(canonical(q)); check(q)
    return seal(q,'z3')
