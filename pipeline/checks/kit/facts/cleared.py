"""Additional constitution indexes authorized by held provenance, not country alone."""
from urllib.parse import urlsplit
from .inventory import PARTS,units,IDX,ROOT,BASE,BLOCK
from .extra import SCHEMA
from .source import sha
import duckdb,json,os,sys,pyarrow.parquet as pq
# Unit, index commit prefix, source note digest prefix, permitted official_url hosts.
# - = missing host; only where the corpus source notes were checked separately.
PROOF='''au 9e8d4c045eda184b 378e6a5eca0b9947d478 www.legislation.gov.au
ki 86420303188997b1 8958d61ebbf63bb889ff www.legislation.gov.uk
nr 678bdfe4036dec0e 86a1281c22a2831b6b89 -
nz 386dbc93c91088a3 86c72a981439ef4fcd8e www.legislation.govt.nz -
sb 43a803a53455e813 184f09689901cb911b35 attorneygenerals.gov.sb
to 7b0f97221e26b2e1 d46b2178890c6f67245e www.ago.gov.to
tv bfe61b1f756c1217 bed47dd62ed157d88ed6 -
vu 46a4aa63dc563601 3b07b8efac8081e869de parliament.gov.vu
ws 87f84fe9daab2e1e ad90fe05d8d3be2e9e57 firebasestorage.googleapis.com
au-tas 37e10c0818a71732 284cbaf95ff393a6e552 -
pg-nsb 8aa8e0f267239c2b c2ec6a8f099ea0a88f50 abg.gov.pg'''
ALLOW={u:(rev,h,set(hosts)) for u,rev,h,*hosts in (x.split() for x in PROOF.splitlines())}

def authorize(part,u,m,urls):
    rev,h,hosts=ALLOW[u]
    assert u.split('-')[0] in BLOCK and part==('sub' if '-' in u else 'national')
    assert m['corpus_commit'].startswith(rev)
    folder=ROOT/('' if part=='national' else part)/'corpora'/m['corpus_repo']
    note=folder/('SOURCES.md' if u in ('nr','au-tas') else 'README.md')
    digest=sha(note.read_bytes());assert digest.startswith(h)
    assert {urlsplit(x).hostname if x else '-' for x in urls}==hosts
    return dict(unit=u,part=part,commit=m['corpus_commit'],note=str(note.relative_to(ROOT)),sha256=digest,hosts=sorted(hosts),acts=len(urls))

def build():
    out=BASE/'tables/inventory-extra-cleared.parquet';tmp=out.with_suffix('.partial')
    db=duckdb.connect(config={'threads':1,'memory_limit':'768MB'});c=dict(mapped_acts=0,provisions=0,proof=[])
    with pq.ParquetWriter(tmp,SCHEMA,compression='zstd') as w:
        for part in ('national','sub'):
            for u,n,m in units(part):
                if u not in ALLOW:continue
                folder=IDX(part)/u
                a=f"from '{folder}/acts.parquet' where kind='constitution'"
                urls=[v[0] for v in db.execute('select official_url '+a).fetchall()];assert len(urls)==n
                proof=authorize(part,u,m,urls);c['proof'].append(proof)
                q=f"""select ?,?,p.prov_id,p.act_id,p.file,coalesce(a.language,'und'),a.cc,p.quality,p.text,p.line_start
                  from '{folder}/provisions.parquet' p join (select distinct act_id,language,cc {a}) a using(act_id)"""
                seen=set()
                for b in db.execute(q,[part,u]).to_arrow_reader(1024):
                    seen.update(b.column(3).to_pylist());c['provisions']+=b.num_rows;w.write_batch(b.rename_columns(SCHEMA.names).cast(SCHEMA))
                assert len(seen)==n;c['mapped_acts']+=n
    assert {x['unit'] for x in c['proof']}==set(ALLOW)
    os.replace(tmp,out);out.with_suffix('.json').write_text(json.dumps(c,indent=1)+'\n');return c['mapped_acts'],c['provisions']

if __name__=='__main__':print(build())
