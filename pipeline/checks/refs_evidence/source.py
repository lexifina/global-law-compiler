"""Resolve version dates, screen titles, and identify source structural nodes."""
from eu import *
from scope import restricted
from trees import TREES,gzip
from functools import lru_cache
BASE=P('/data/lint')
ASOF='2026-12-17'
CURRENT=set('fr es ee se lu nl ie at li it de mt cz be sk gb ch dk fi bg pt mc lv lt'.split())
def iso(x):
    try:return date.fromisoformat(str(x)).isoformat()
    except ValueError:return None

def localfile(base,path):
    if not path or '..' in P(path).parts or P(path).is_absolute() or T.metadata(path):return None
    f=base/path
    if not f.is_file() or f.is_symlink() or not f.resolve().is_relative_to(base.resolve()):return None
    return f

def pre(base,path,n=1600):
    f=localfile(base,path)
    if not f:return ''
    with f.open('rb') as stream:return stream.read(n).decode('utf8','ignore')

def field(rx,text):
    m=re.search(rx,text,re.M);return m[1] if m else None

def setup(p,u):
    a=T.folder(p,u);m=T.read(a/'META.json');repo=m.get('corpus_repo') or 'unknown'
    b=BASE/('' if p=='national' else p)/'corpora'/repo
    if m.get('landing_source') and str(m.get('landing_source')).startswith('/data/lint/'):b=P(m['landing_source'])
    info=b/'corpus.json';titles={};trees={};asof=None;basis=None
    if p=='national' and u in TREES:
        with gzip.open(u+'.gz','rt') as f:trees=json.load(f)
    if p=='national' and u=='lu':
        csv.field_size_limit(5000000)
        with (b/'lois.csv').open() as f:
            for r in csv.DictReader(f):titles[r['eli']]=r['titre'] or r['nom']
    if p=='national' and u=='at':
        folders=T.read(b/'data/ordner.json')
        for r in T.read(b/'data/fassungen.json')['acts']:
            if r.get('slug') in folders:titles[folders[r['slug']]]=r.get('kurztitel') or r.get('titel')
    if info.is_file() and (u in CURRENT or u.startswith(('nl-','ee-rt-','si-national-'))):
        j=T.read(info)
        if p=='national' and u in CURRENT:asof=iso(j.get('record_to'));basis='consolidation:record_to'
        elif p=='nat2' and u.startswith('ee-rt-') and 'Consolidated texts in force on '+str(j.get('checked_on')) in pre(b,'README.md'):
            asof=iso(j.get('checked_on'));basis='RT:consolidated'
        elif p in ('sub','local') and 'in force on '+str(j.get('checked_on')) in str(j.get('history','')):
            asof=iso(j.get('checked_on'));basis='CVDR:consolidated'
        elif p=='nat2' and u=='si-national-secondary' and 'Registry marked in force' in j.get('history',''):
            asof=iso(j.get('checked_on'));basis='PISRS:consolidated'
    if p=='national' and u=='je':
        readme=(b/'README.md').read_text()
        if 'Official consolidated legislation' in readme:
            asof=iso(field(r'Versions after (\d{4}-\d\d-\d\d)\*\*, when the record was last retrieved',readme));basis='JLIB:consolidated'
    return b,titles,trees,asof,basis

def actmeta(state,u,act,title,path,year,enacted,start,end,status,history,rstatus,rend):
    b,titles,_,asof,basis=state
    if not title:title=titles.get(act)
    if not title and u=='fr':title=field('^# (.+)',pre(b,act+'/index.md'))
    if not title or restricted(title) or T.metadata(path or ''):return None
    if u=='pl':
        pp=pre(b,act+'/README.md');asof=iso(field(r'stan na (\d{4}-\d\d-\d\d)',pp));basis='PL:stan-na'
    if u=='si-national-secondary':
        pp=pre(b,path)
        if 'neuradno-precisceno-besedilo/' not in pp:asof=iso(field(r'^date: "([0-9-]+)"',pp));basis='SI:original'
    # A repository cutoff is not a text date for an as-published subseries.
    rel=(path or '').lower().lstrip('./')
    if basis=='consolidation:record_to' and (
          history=='enacted' or (u=='fi' and not rel.startswith('laki/'))
          or (u=='ee' and not rel.startswith('seadused/'))
          or (u=='mt' and not rel.startswith(('sl/','cap/')))
          or (u=='pt' and (rstatus!='in-force' or rel.startswith('reguladores/')))
          or (u=='nl' and rel.startswith('verdrag/'))):
        asof=None;basis=None
    if u=='je' and (history!='current' or rstatus!='in-force'):asof=None;basis=None
    if not asof:
        asof=iso(enacted);basis='enacted'
        if not asof and iso(start):asof=iso(start);basis='effective-from'
        if not asof and year and 1800<=int(year)<=2026:asof=str(year)+'-01-01';basis='year-lower-bound'
    block=None
    if status not in ('unknown','in-force','in_force',None) or rstatus not in ('unknown','in-force','in_force',None):block='citing-status'
    if iso(end) or iso(rend):block='citing-ended-or-bounded'
    if not asof or asof>ASOF or (iso(start) and iso(start)>ASOF):block='citing-date'
    if asof and iso(start) and iso(start)>asof:block='citing-version'
    if asof and year and int(year)>int(asof[:4]):block='citing-version'
    return asof,basis if asof else None,block,title

@lru_cache(24)
def filebytes(base,path):
    f=localfile(base,path)
    if f and f.stat().st_size<=25000000:
        raw=f.read_bytes();return raw,hashlib.sha256(raw).hexdigest()
    return b'',None

def ast(state,file,t,a,b,lo,hi):
    base,_,trees,_,_=state
    if not trees:return None
    tok=T.uid(file)
    if tok not in trees:return None
    if not trees[tok]:return 'ambiguous'
    h,nodes=trees[tok];raw,sig=filebytes(base,file)
    if sig!=h:return 'changed'
    block=t.encode();start=raw.find(block)
    if start>=0 and raw.find(block,start+1)<0:
        l=start+len(t[:a].encode());r=l+len(t[a:b].encode())
    else:
        lines=raw.splitlines(keepends=True);prefix=sum(map(len,lines[:max((lo or 1)-1,0)]));window=b''.join(lines[(lo or 1)-1:hi]);needle=t[a:b].encode()
        if window.count(needle)!=1:return 'unaligned'
        l=prefix+window.find(needle);r=l+len(needle)
    kinds={k for i,j,k in nodes if i<r and l<j};
    for bad in ('annex','recital','preamble','note','heading','signature','uncertain'):
        if bad in kinds:return bad
    return 'provision' if kinds=={'provision'} and any(i<=l and r<=j for i,j,k in nodes) else 'unaligned'
