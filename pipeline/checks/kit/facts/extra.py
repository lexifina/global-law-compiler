"""Indexed supplementary and whole-act manifests. Never open answer keys."""
import json,os,sys,re
from collections import defaultdict,Counter
import duckdb,pyarrow as pa,pyarrow.parquet as pq
from .inventory import BASE,IDX,BLOCK,PARTS
from .batch import TABLES,CASES,records

# Priority by size and diversity; sample provisions, not hits.
GROUPS={'more':'ru:ru uk:ua id:id vi:vn bg:bg','large':'fr:be pt:br es:mx zh:cn en:us','west':'fr:fr es:es pt:pt it:it ro:ro','north':'en:ie en:gb nl:nl de:de fi:fi',
        'east':'ar:eg tr:tr ja:jp zh:tw ko:kr','central':'pl:pl cs:cz hu:hu el:gr hr:hr'}
SCHEMA=pa.schema([(k,pa.string()) for k in 'part unit prov_id act_id file language cc quality text'.split()]+[('line_start',pa.int64())])


def extra(name,limit=10000):
    out=TABLES/('inventory-extra-'+name+'.parquet');tmp=out.with_suffix('.partial')
    db=duckdb.connect(config={'threads':1,'memory_limit':'2GB'});counts=Counter();unseen=defaultdict(set);missing=Counter()
    if name=='unseen':
        for v in records(CASES/'unseen.parquet'):
            doc=v['doc'];key=(doc['part'],doc['unit']);part,u=key
            assert part in PARTS and re.fullmatch('[a-z0-9-]+',u) and u.split('-')[0] not in BLOCK
            if v.get('origin'):assert IDX(part)/u/'provisions.parquet'==__import__('pathlib').Path(v['origin'])
            unseen[key].add(doc['act_id'])
        src=[(p,u,None) for p,u in sorted(unseen)]
    else:src=[('national',s[3:],s[:2]) for s in GROUPS[name].split()]
    with pq.ParquetWriter(tmp,SCHEMA,compression='zstd') as w:
        for part,u,l in src:
            folder=IDX(part)/u;m=json.loads((folder/'META.json').read_bytes());langs=m.get('languages') or []
            default=langs[0] if len(langs)==1 else 'und'
            assert u.split('-')[0] not in BLOCK
            if l:
                af="where language=? and kind in ('statute','code','treaty')"
                if u in ('ru','vn'):af="where language=? and kind='other'"
                pf=f"where p.quality='ok' and length(p.text) between 40 and 1800 order by hash(p.prov_id||'facts16'),p.file,p.line_start limit {int(limit)}"
                args=[l]
            else:
                af="where act_id in (select unnest(?))";pf='';args=[sorted(unseen[part,u])]
            sql=f"""select ? as part, ? as unit,p.prov_id,p.act_id,p.file,coalesce(a.language,?) as language,
                a.cc,p.quality,p.text,p.line_start from '{folder}/provisions.parquet' p join
                (select distinct act_id,language,cc from '{folder}/acts.parquet' {af}) a using(act_id) {pf}"""
            seen=set()
            for b in db.execute(sql,[part,u,default,*args]).to_arrow_reader(1024):
                seen.update(b.column(3).to_pylist());w.write_batch(b.cast(SCHEMA));counts['provisions']+=b.num_rows
            counts['mapped_acts']+=len(seen);counts['units']+=1
            if not l:counts['acts']+=len(args[0]);counts['not_mapped']+=len(set(args[0])-seen)
            else:print(name,l,u,counts,flush=True)
            if counts['units']%50==0:print(name,counts,flush=True)
    os.replace(tmp,out);out.with_suffix('.json').write_text(json.dumps(counts,indent=1)+'\n');print(name,counts,flush=True)
    return counts

if __name__=='__main__':extra(*sys.argv[1:])
