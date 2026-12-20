"""Feeder interface. From detect: from guards.loader62 import load_holds, decide.
Load once per draw. Compare digest again before dispatch and release. 'keep'
is a necessary condition only: caller enforces all external requirements,
including locks/reservations, scope, current cell pauses and source proof.
"""
from .guards import (origin,kind,span,screen,margin,gazette,brackets,references,
                     KINDS, GUARDS, Path, dataclass, hashlib, json, re)
ROOT=Path(__file__).resolve().parent

def _sha(s):return hashlib.sha256(s.encode()).hexdigest()[:28]

def _check(b):
    if not b:raise ValueError('Invalid or incomplete holds policy')

@dataclass(frozen=True)
class Policy:
    digest:str
    rounds:frozenset
    kinds:frozenset
    keys:frozenset
    acts:frozenset
    files:frozenset
    texts:frozenset
    tags:frozenset
    fps:frozenset
    clips:frozenset
    cells:frozenset
    languages:frozenset
    allowed:frozenset
    en_kinds:frozenset
    en_codes:frozenset
    pins:frozenset
    require_pin:bool

def _items(a):
    _check(type(a)==list and a and all(isinstance(x,str) and x for x in a))
    return a

def _tuples(a,n):
    _check(isinstance(a,list) and a and all(len(_items(x))==n for x in a))
    return set(map(tuple,a))

def load_holds():return _parse((ROOT/'holds.json').read_bytes())

def _parse(raw):
    doc=json.loads(raw)
    _check(type(doc)==dict and set(doc)-{'owner_note'}=={'t','holds'} and
           isinstance(doc['t'],str) and doc['t'].strip() and type(doc['holds'])==list and doc['holds'])
    if 'owner_note' in doc:
        _check(isinstance(doc['owner_note'],str) and doc['owner_note'].strip())
    buf={k:set() for k in Policy.__annotations__ if k not in ('digest','require_pin')}
    allowed=set(KINDS.values());codes=None;pins=None;seen=set();english=set()
    labels={'Repeated word':'margin','Numbers and dates':'gazette','Punctuation':'brackets',
            'Dead references':'references','List numbering':'margin'}
    for r in doc['holds']:
        _check(set(r)-{'opened','opened_why','note'}=={'group','reason','rule','since','guard','status'} and
            all(isinstance(s,str) and s.strip() for s in r.values()))
        _check(r['status'] in ('held','open') and r['guard'] in {'none',*(f.__name__ for f in GUARDS)})
        if {'opened','opened_why'} & set(r):
            _check({'opened','opened_why'}<=set(r) and r['status']=='open')
        _check(r['rule'] not in seen);seen.add(r['rule'])
        op,_,s=r['rule'].partition(' ');v=json.loads(s)
        _check(op in ('round','kind','keys','stop','lang','except','english-except','english-kind','cells','screen','external'))
        if op=='external':
            _check(v and type(v) in (list,str,dict));continue
        if op=='screen':
            _check(v in labels and r['guard']==labels[v]);continue
        if op.startswith('english-'):
            _check(op not in english);english.add(op)
            if r['status']=='open':
                _check(r['guard']=={'english-kind':'gazette','english-except':'margin'}[op])
            c=set(_items(v['countries']))
            _check(codes is None or c==codes);codes=c
            if op=='english-kind':
                _check(set(v)=={'countries','kind'} and v['kind']=='Numbers and dates')
                if r['status']=='held':buf['en_kinds'].add(v['kind'])
            else:
                _check(set(v)=={'countries','pins'})
                p=_tuples(v['pins'],2)
                if r['status']=='held':pins=p if pins is None else pins&p
            continue
        if r['status']=='open':
            if op=='kind':_check(v in labels and labels[v]==r['guard'])
            continue
        if op=='round':
            _check(re.fullmatch(r'f[0-9]{4}',v));buf['rounds'].add(v)
        elif op=='kind':
            _check(v in KINDS.values());buf['kinds'].add(v)
        elif op=='keys':buf['keys'].update(_items(v))
        elif op=='lang':
            _check(re.fullmatch('[a-z]{2,3}',v));buf['languages'].add(v)
        elif op=='cells':buf['cells'].update(_tuples(v,3))
        elif op=='except':
            _check(set(_items(v))<=set(KINDS.values()));allowed.intersection_update(v)
        elif op=='stop':
            _check(set(v)-{'text'}=={'batch','key','file','fp','tag','clip'} and re.fullmatch('f[0-9]{4}',v['batch']))
            # Resolve only an exact metadata match; never retain a passage.
            p=ROOT.parent.parent/'feeder'/(v['batch']+'.json')
            m=[x for x in json.loads(p.read_bytes())['rows'] if x['key']==v['key']]
            _check(len(m)==1);x=m[0]
            _check(x['cc'] and x['act'] and _sha(x['file'])==v['file'] and _sha(x['tag'])==v['tag'] and
                   x['pos'].split(':')[0]==v['fp']==x['tag'].split(':')[0] and x['cliphash']==v['clip'])
            buf['acts'].add((x['cc'].lower(),x['act']));buf['keys'].add(v['key'])
            for field,to in [('file','files'),('tag','tags'),('fp','fps'),('clip','clips'),('text','texts')]:
                if field=='text' and field not in v:continue
                _check(re.fullmatch('[0-9a-f]{32}' if field=='fp' else '[0-9a-f]{28}',v[field]))
                buf[to].add(v[field])
    _check(len(english)==2)
    _check(allowed and buf['acts'] and buf['keys'] and buf['rounds'] and codes)
    buf.update(allowed=allowed,en_codes=codes,pins=pins or set())
    return Policy(hashlib.sha256(raw).hexdigest(),require_pin=pins is not None,
                  **{k:frozenset(v) for k,v in buf.items()})

_FAMILY={'Repeated word':'repeated words','Wording':'missing words',
         'List numbering':'numbering','Numbers and dates':'numbers and dates',
         'Punctuation':'punctuation','Dead references':'dead references'}

def decide(x,t,holds):
    """Single flag veto. Require unflattened, unmasked text and metadata.
    pinned=True attests digital1 membership at shortlist and full proof at final.
    A key may be missing on the shortlist; Used must resolve before dispatch.
    """
    h=holds;k=kind(x);batch=x.get('batch') or ''
    if not re.fullmatch('f[0-9]{4}',batch):return 'drop','policy:batch'
    if batch in h.rounds:return 'drop','policy:round'
    if k in h.kinds or k not in h.allowed:return 'drop','policy:kind'
    if ('k' in x and x['k'] not in KINDS) or ('kind' in x and k!=x['kind']):return 'drop','policy:kind-mismatch'
    if not t or not all(x.get(s) for s in ('lang','cc','act','part','unit','file')):return 'drop','policy:metadata'
    cc=x['cc'].lower();lang=re.split('[-_]',x['lang'].lower())[0]
    if lang in h.languages:return 'drop','policy:language'
    if (_FAMILY[k],x['lang'],x.get('level')) in h.cells:return 'drop','policy:cell'
    if (cc,x['act']) in h.acts:return 'drop','policy:source-act'
    if any(x.get(f) in h.keys for f in ('key','id','cliphash','evidence','group','tag','pos')):return 'drop','policy:reserved'
    if _sha(x['file']) in h.files or _sha(t) in h.texts:return 'drop','policy:source'
    if _sha(x.get('tag') or '') in h.tags or x.get('cliphash') in h.clips:return 'drop','policy:finding'
    if any((x.get(f) or '').partition(':')[0] in h.fps for f in ('tag','pos','fp')):return 'drop','policy:provision'
    if not any(x.get(f) for f in ('tag','fp','pos')):return 'drop','policy:missing-locator'
    if lang=='en' or cc in h.en_codes:
        if k in h.en_kinds:return 'drop','policy:english-kind'
        if h.require_pin and ((x['part'],x['unit']) not in h.pins or x.get('pinned') is not True or origin(x)!='digital'):
            return 'drop','policy:english-source'
    return screen(x,t)
