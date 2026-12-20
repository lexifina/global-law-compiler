"""EU register acquisition, without detector assessments. Internal use only."""
import sys,os,csv,json,io,re,hashlib,time,urllib.request,urllib.parse
from datetime import date,datetime,timezone
from pathlib import Path as P
sys.path[:0]=['../guards','/data/lint/engine']
import test_guards as T
from lawlint.ref import eu_cite as E
RAW=P('/data/lint/ref/eu/raw/cellar'); LIVE=P('live');EP='https://publications.europa.eu/webapi/rdf/sparql'
letters={'directive':'L','regulation':'R','decision':'D','framework_decision':'F'}
def cand(h):
    if h['form']=='celex':return [h['celex']]
    if h['form'] not in ('act','list','hu'):return []
    a,b=h['a'],h['b']; kind=h.get('kind'); l=letters.get(kind,'LRDF')
    # Directives are year/number even with N°, regulations are number/year before 2015.
    y,n=(b,a) if (h['has_no'] and kind!='directive') or (kind=='regulation' and not(len(a)==4 and 2015<=int(a)<=2026)) else (a,b)
    # Bare numbers: no kind inferred from order alone.
    pairs=[(y,n)] if kind or h['has_no'] else [(y,n),(n,y)]
    if kind and not E._year(y) and E._year(n):pairs=[(n,y)]
    return [f'3{E._year(s)}{k}{int(t):04d}' for s,t in pairs if E._year(s) for k in l]

def prep():
    d=T.db()
    wanted={m[2:] for m, in d.sql("select distinct mark from 'pin.parquet' where mark is not null and not ambiguous").fetchall()}
    for l,r in d.sql("select distinct lang,cite from 'coords.parquet' join 'pin.parquet' using(key) where mark is null").fetchall():
        for h in E.find(r,l or '',False):wanted.update(cand(h))
    permitted={c for c,t in d.sql("select celex,title from '/data/lint/ref/eu/acts.parquet'").fetchall() if c in wanted and t and not T.restricted(t)}
    # Build independent CELEX index including alternative readings from raw official pages
    # (identifier only for non-targets). Restrict status lookups to screened targets.
    ids=set(); held={}; digests={}
    for p in sorted(RAW.glob('acts-*.csv')):
        digests[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()
        with p.open() as f:
            for r in csv.DictReader(f):
                c=r['c']
                if not re.fullmatch('3[0-9]{4}[LRDF][0-9]{4}',c):continue
                ids.add(c)
                if c in permitted:held.setdefault(c,set()).add((r['f'],r['eiv'],r['eov']))
    print(len(wanted),len(permitted),len(held),len(ids))
    T.output('eu-index.json',sorted(ids));T.output('archive.json',{k:sorted(v) for k,v in sorted(held.items())});T.output('archive.sha.json',digests)

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args):return None

def retrieve():
    LIVE.mkdir(exist_ok=True);stop=LIVE/'STOP'
    if stop.exists():raise SystemExit('fetch disabled')
    prior=set()
    for p in LIVE.glob('*.json'):prior.update(T.read(p)['asked'])
    cs=sorted(set(T.read('archive.json'))-prior);op=urllib.request.build_opener(NoRedirect())
    for i in range(0,len(cs),160):
        batch=cs[i:i+160]
        q='''PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT DISTINCT ?c ?f ?eiv ?eov WHERE {
 VALUES ?c { %s }
 ?w cdm:resource_legal_id_celex ?c .
 OPTIONAL { ?w cdm:resource_legal_in-force ?f }
 OPTIONAL { ?w cdm:resource_legal_date_entry-into-force ?eiv }
 OPTIONAL { ?w cdm:resource_legal_date_end-of-validity ?eov }
}''' % ' '.join('"'+c+'"^^xsd:string' for c in batch)
        req=urllib.request.Request(EP,data=urllib.parse.urlencode({'query':q}).encode(),headers={'User-Agent':'global-law-compiler/0.1','Accept':'text/csv'})
        time.sleep(1.2)
        try:
            with op.open(req,timeout=65) as r:
                b=r.read();assert r.status==200 and 'csv' in r.headers.get('Content-Type','').lower()
            it=csv.DictReader(io.StringIO(b.decode('utf8')));assert it.fieldnames==['c','f','eiv','eov'];rows=list(it);assert rows and all(t['c'] in batch for t in rows)
            digest=hashlib.sha256(b).hexdigest();f=LIVE/digest;f.with_suffix('.csv').write_bytes(b)
            stamp=datetime.now(timezone.utc).isoformat();T.output(str(f)+'.json',dict(asked=batch,query=q,sha256=digest,at=stamp,url=EP))
            print(i,len(batch),len(rows),stamp)
        except Exception as exc:
            stop.write_text(str(type(exc))+' '+str(exc)[:100]);raise
if __name__=='__main__':
    {'prep':prep,'retrieve':retrieve}[sys.argv[1]]()
