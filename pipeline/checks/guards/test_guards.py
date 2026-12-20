"""Run in work/detect/guards: python test_guards.py [--paired].
No model, no admission path; no passages written to disk. Results are
aggregate counts and the membership fingerprint of a fixed random draw.
"""
from pathlib import Path as P
import csv, sys, json, hashlib, re, collections as C, itertools, time, os
import duckdb
import guards as G
TC=P('.')
sys.path.insert(0,str(TC.resolve()))
from private08 import patt
L=P('../../waves/coverage/ledger_snapshot.parquet')
QA=P('../../qa')
FEED=P('../../feeder')
SEED='20261217guards|'
PAIRS=(('Repeated word','en'),('Numbers and dates','en'),('Punctuation','en'),('Punctuation','fr'),
       ('List numbering','pl'),('Dead references','fr'),('Dead references','et'),('Dead references','de'))
KINDS=tuple(sorted(set(k for k,l in PAIRS)))
tax=re.compile(P('../scope.re').read_text().strip())
extra=re.compile(r'(?i)loi[-_ ]+(?:de[-_ ]+)?finances|budget[-_ ]+act|finanza|tributos|levies|accise|registratierechten|einfuhr|\b(?:iva|vat|gst|taxes|fiscal|steuergesetz|steuerrecht|imposto|impôt|belasting|impuesto|vergi)\b|(?:^|[/_-])tax(?:$|[/_-])|@|\b(?:passport|matricule|birthdate|surname|appoint(?:ing|ments?)?|nominations?|naturalisation|personnel|nominatif|roster)\b')
def restricted(t):return bool(tax.search(t) or extra.search(t) or patt.search(t))
def metadata(t):return bool(tax.search(t) or extra.search(t))
def read(p): return json.loads(P(p).read_bytes())
def digest(t):return hashlib.sha256(t.encode()).hexdigest()
def uid(t):return digest(t)[:28]
def db():return duckdb.connect(config={'threads':1,'memory_limit':'2200MB','temp_directory':'./tmp','preserve_insertion_order':'false'})
def folder(p,u):return P('/data/lint')/('' if p=='national' else p)/'index'/u
def rows(cur):
    cols=[v[0] for v in cur.description]
    while batch:=cur.fetchmany(4096):
        for r in batch:yield dict(zip(cols,r))
def output(p,j):
    tmp=P(p+'.new');tmp.write_text(json.dumps(j,ensure_ascii=False,indent=1)+'\n');tmp.replace(p)

def audit():
    v={}
    for n in ('99','104'):
        rs=list(csv.DictReader((QA/('audit'+n)/'audit.tsv').open(),delimiter='\t'))
        assert sum(r['verdict']=='not_real' for r in rs)==(6 if n=='99' else 12)
        v.update({r['id']:r['verdict'] for r in rs})
    assert len(v)==800
    xs=[x for x in map(json.loads,(QA/'audit99/items.jsonl').open()) if v[x['key']]=='not_real']
    assert len(xs)==18 and all(x['scope']=='law' for x in xs)
    return xs,set(v)

STOP,FILE,TEXT,TAG=read(TC/'hold08.sha')
# Unconditional source exclusions; load only the comparison fields, not the evidence.
STOPACT={(r['cc'],r['act']) for f in ('f0011','f0053') for r in read(FEED/(f+'.json'))['rows'] if f=='f0053' or r['key']==STOP or r['tag']==TAG or uid(r.get('file',''))==FILE}
assert STOPACT

def excludes(d):
    a=audit()[1]|{STOP,'be1d20e359199402','3f26c2af1ab083c13d1547fa6d15','3200144209b6d212c6f525f31708','db608dc798d7e69cfbe949f0a827'}
    a.update((TC/'raw_extra.keys').read_text().splitlines());a.update(read('../readlead/doubtful.json'))
    for f in TC.glob('tcqa*.draw.json'):
        if f.stat().st_size and len(read(f).get('draw',[]))>150:continue  # invitation frames, not reservations
        j=read(f)
        for x in (j.get('draw',[]) if isinstance(j,dict) else j):
            if isinstance(x,dict) and 'key' in x:a.add(x['key'])
    for f in (37,45,46,54,58,59,62,68,69):
        p=FEED/f'f{f:04d}.json'
        if p.exists():a.update(x['key'] for x in read(p)['rows'])
    a|={k for s,k in d.execute("from '../ledger/identity.parquet' select source,key where key<>source").fetchall() if s in a}
    return a

# Primary Cartesian frame: same five kinds AND same five languages.
# Also keep the narrower exact observed-pairs test (run first), transparently.
PAIRED='--paired' in sys.argv
LANGS=tuple(sorted(set(l for k,l in PAIRS)))
FRAME=PAIRS if PAIRED else tuple(itertools.product(KINDS,LANGS))

def sample(d):
    no=excludes(d)
    rs=list(rows(d.execute(f"""select key,cc,level,lang,act,prov,part,unit,kind,words,url,why,status
        from '{L}' where scope='law' and not ambiguous and status in ('copy','official')
        and (kind,lang) in {FRAME} order by md5('{SEED}'||key),key""")))
    return [r for r in rs if r['key'] not in no and (r['cc'],r['act']) not in STOPACT
            and not metadata(' '.join(r[k] or '' for k in ('act','url')))]

def metas(d,rs):
    keys={x['key'] for x in rs}
    data={r['key']:r for r in rows(d.execute("""select i.key,x.file,x.pos from '../ledger/decisions.parquet' x
        join '../ledger/identity.parquet' i using(source) where i.key in (select unnest(?))
        qualify row_number() over(partition by i.key order by x.pos,x.file)=1""",[list(keys)]))}
    for r in rows(d.execute("select key,file,title,tax from '../ledger/findings.parquet' where key in (select unnest(?))",[list(keys)])):
        data.setdefault(r['key'],r)
    return data

def loc(x,t):
    if x.get('pos'):
        fp,a,b=x['pos'].split(':');x.update(a=int(a),b=int(b))
        return bool(G.span(x,t))
    if x['kind'] not in ('Repeated word','Numbers and dates'):return True
    q=re.match(r"^['\"](.{1,180}?)['\"]:",x.get('why') or '')
    if not q:return False
    v=q[1].strip();pat=r'\s+'.join(map(re.escape,v.split()))
    m=re.search(pat,t,re.I)
    if not m:return False
    x.update(a=m.start(),b=m.end());return True

def hydrate(d,rs,negative=False):
    m=metas(d,rs)
    blocked=C.Counter();res={};groups=C.defaultdict(list)
    for x in rs:
        y=m.get(x['key'],{})
        x.update(y)
        if not negative and (x.get('tax') or metadata(x.get('file') or '') or restricted(x.get('title') or '') or uid(x.get('file') or '')==FILE):
            blocked['scope']+=1;continue
        # Old reference checks are defined on the citation excerpt. Do not
        # retrieve the underlying act. In particular do not expand title cases.
        if x['kind']=='Dead references' and len(x.get('words') or '')>55 and not x.get('pos'):
            t=x['words']
            if not negative and restricted(t):blocked['scope']+=1;continue
            res[x['key']]=(x,t,'citation');continue
        groups[x['part'],x['unit']].append(x)
    for (p,u),xs in groups.items():
        if not p or not u:blocked['no-folder']+=len(xs);continue
        root=folder(p,u);f=root/'provisions.parquet';ac=root/'acts.parquet'
        if not f.exists() or not ac.exists():blocked['no-index']+=len(xs);continue
        acts=list({x['act'] for x in xs})
        titles=d.execute('select act_id,title from read_parquet(?) where act_id in (select unnest(?))',[str(ac),acts]).fetchall()
        safe={a for a,t in titles if t and not restricted(t)}-{a for a,t in titles if not t or restricted(t)}
        picks=[x for x in xs if negative or x['act'] in safe];blocked['title']+=len(xs)-len(picks)
        if not picks:continue
        matches=C.defaultdict(list)
        for a,b,file,q,t in d.execute('select act_id,prov_id,file,quality,text from read_parquet(?) where act_id in (select unnest(?)) and prov_id in (select unnest(?))',[str(f),[x['act'] for x in picks],[x['prov'] for x in picks]]).fetchall():
            matches[a,b].append((file,q,t))
        for x in picks:
            z=matches[x['act'],x['prov']]
            if len(z)!=1 or not z[0][2]:blocked['nonunique/index']+=1;continue
            file,q,t=z[0]
            if not negative and (metadata(file or '') or uid(file or '')==FILE or uid(t)==TEXT):blocked['file']+=1;continue
            x.update(file=file,quality=q)
            if not loc(x,t):blocked['no-locator']+=1;continue
            if x.get('pos'):
                h=hashlib.blake2b(('\0'.join([x['cc'],x['level'],x['lang'],x['act'],x['prov'] or '',t])).encode(),digest_size=16).hexdigest()
                if h!=x['pos'].split(':')[0]:blocked['fp']+=1;continue
            a,b=G.span(x,t) or (0,0)
            if not negative and restricted(t[max(0,a-145):b+145]):blocked['context']+=1;continue
            res[x['key']]=(x,t,'position' if x.get('pos') else 'index')
    return [res[x['key']] for x in rs if x['key'] in res],blocked

def score(rs):
    stats=C.defaultdict(C.Counter);reasons=C.Counter();counts=C.Counter();hits=[]
    for x,t,via in rs:
        k=x['kind']+'/'+x['lang'];r=stats[k];r['n']+=1
        fmt=G.origin(x);r[fmt]+=1;counts[via]+=1
        if x.get('status'):counts[x['status']]+=1
        why=[]
        for fn in G.GUARDS:
            action,note=fn(x,t)
            if action=='drop':why.append(note);r[fn.__name__]+=1;reasons[note]+=1
        r['keep' if not why else 'drop']+=1
        if x.get('n'):hits.append([x['n'],fmt,why])
    return dict(n=len(rs),kept=sum(v['keep'] for v in stats.values()),by_pair=dict(stats),reasons=reasons,via=counts,audit=hits)

def check():
    d=db();mark=L.stat();neg,_=audit();cases,missing=hydrate(d,neg,True);n=score(cases)
    print('audit',n['n'],n['kept'],n['audit'],missing,flush=True)
    draw=sample(d);rs=[];skip=C.Counter();i=0
    while len(rs)<1000:
        take=draw[i:i+max(150,round((1000-len(rs))*1.2))];assert take
        vals,blocks=hydrate(d,take);rs.extend(vals);skip.update(blocks);i+=len(take)
        print('draw',i,len(rs),skip,flush=True)
    rs=rs[:1000];d.close();p=score(rs);print('positive',p,flush=True)
    assert len({x['key'] for x,t,w in rs})==1000 and {x['kind'] for x,t,w in rs}==set(KINDS) and {x['lang'] for x,t,w in rs}==set(LANGS)
    assert L.stat().st_mtime_ns==mark.st_mtime_ns,'snapshot changed, repeat'
    output('paired.json' if PAIRED else 'results.json',dict(frame=FRAME,ledger=[mark.st_size,mark.st_mtime_ns],seed=SEED,real_keys_sha256=digest('\n'.join(x['key'] for x,t,w in rs)),
            before_hydration=len(draw),attempted_with_overdraw=i,skipped_including_overdraw=skip,negative=n,positive=p))
    assert len(cases)==18 and n['kept']==0 and p['kept']>=980

if __name__=='__main__':
    if sys.argv[1:] not in ([],['--paired']):raise SystemExit('expected [--paired]')
    check()
