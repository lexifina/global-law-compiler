"""Build a real stream annotation index; assertions about these exact strings, not the language parser or a vote outcome."""
from pathlib import Path
import json,gzip,re,sys,hashlib,collections,urllib.parse
H=lambda b:hashlib.sha256(b).hexdigest()
def j(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
# Narrow lexical labels, deliberately unqualified. No generic 'majority'.
patterns={'jp':('laws.e-gov.go.jp',r'過半数|三分の二以上'),
 'nl':('wetten.overheid.nl',r'\b(?:meer dan de helft|volstrekte meerderheid)\b'),
 'pl':('api.sejm.gov.pl eli.gov.pl',r'\bbezwzględn\w+ większoś\w+\b')}
def annotate(cc,t):
    pieces=[];last=0
    for m in re.finditer(patterns[cc][1],t,re.I):
        if last<m.start():pieces.append([t[last:m.start()],None])
        pieces.append([m[0],[2,3,'inclusive'] if m[0]=='三分の二以上' else [1,2,'strict']]);last=m.end()
    if last<len(t):pieces.append([t[last:],None])
    return pieces

def fetch():
    import pyarrow.parquet as pq
    from census import run1, validate
    rows=[];seen=set()
    for cc in patterns:
        for f in sorted(Path('scan').glob(cc+'-*.gz')):
            work={}
            for s in gzip.open(f):
                rule=json.loads(s);validate(rule);r=rule['source'];t=rule['text']
                assert r['collection']=='index/'+cc and r['sig']==f.stem[3:] and r['cc']==cc
                if len(t)>1400 or r['sha256'] in seen or urllib.parse.urlparse(r['url']).hostname not in patterns[cc][0].split():continue
                if any(ord(c)<32 and c not in '\n\t\r' for c in t):continue
                pieces=annotate(cc,t)
                if not any(p[1] for p in pieces):continue
                key=(r['act'],r['provision']);assert key not in work
                work[key]=dict(source=r,text=t,pieces=pieces)
                seen.add(r['sha256'])
            d=run1.base/'index'/cc;assert run1.sig(d)==f.stem[3:];p=d/'provisions.parquet'
            sha=H(p.read_bytes());n=0
            for batch in pq.ParquetFile(p).iter_batches(columns=['act_id','prov_id','text'],use_threads=False):
                run1.ready()
                for i,(a,v) in enumerate(zip(batch.column(0).to_pylist(),batch.column(1).to_pylist())):
                    if (a,v) in work:
                        z=work.pop((a,v));assert z['text']==batch.column(2)[i].as_py()
                        z.update(ordinal=n+i,file_sha=sha);rows.append(z)
                n+=batch.num_rows
            assert not work
    # one input per provision and text. Pick the shorter streams, round-robin by country.
    order=[]
    for cc in patterns:
        order.extend((i,z) for i,z in enumerate(sorted((z for z in rows if z['source']['cc']==cc),key=lambda z:len(z['text']))))
    chosen=[z for i,z in sorted(order,key=lambda e:e[0])[:105]]
    print(len(rows),len(chosen),collections.Counter(z['source']['cc']for z in chosen),max(len(z['text'])for z in chosen))
    assert len(chosen)>=100
    with gzip.open('inputs.gz.new','wt') as f:
        for z in chosen:f.write(j(z)+'\n')
    Path('inputs.gz.new').rename('inputs.gz')
if __name__=='__main__':fetch()
