"""Enumerate constitution candidates from the provision indexes only."""
import json, os, sys
from pathlib import Path
from collections import Counter
import duckdb, pyarrow as pa, pyarrow.parquet as pq
from .source import ROOT

PARTS=['national','nat2','sub','local','intl']
BASE=Path(__file__).parent
IDX=lambda part:ROOT/('' if part=='national' else part)/'index'
BLOCK=set('at cl au nz hk ki to vu sb fj ws tv nr pg'.split())


def units(part):
    for f in sorted(IDX(part).glob('*/META.json')):
        m=json.loads(f.read_bytes());n=m['counts'].get('kinds',{}).get('constitution',0)
        if n:yield f.parent.name,n,m


def index(part):
    out=BASE/'tables'/('inventory-'+part+'.parquet');tmp=out.with_suffix('.partial');db=duckdb.connect(config={'threads':1,'memory_limit':'1536MB'})
    schema=pa.schema([(k,pa.string()) for k in 'part unit prov_id act_id file language cc quality text'.split()]+[('line_start',pa.int64())]);c=Counter();missing=[]
    with pq.ParquetWriter(tmp,schema,compression='zstd') as w:
        for unit,n,m in units(part):
            c['acts']+=n
            if unit.split('-')[0] in BLOCK:c['excluded_acts']+=n;continue
            folder=IDX(part)/unit
            if not (folder/'provisions.parquet').exists():c['no_prov_file']+=n;continue
            lang=m.get('languages') or []
            sql=f"""select ? as part, ? as unit,p.prov_id,p.act_id,p.file,coalesce(a.language,?) as language,
             a.cc,p.quality,p.text,p.line_start from '{folder}/provisions.parquet' p join
             (select distinct act_id,language,cc from '{folder}/acts.parquet' where kind='constitution') a using(act_id)"""
            found=set()
            for t in db.execute(sql,[part,unit,lang[0] if len(lang)==1 else 'und']).to_arrow_reader(2048):
                c['provisions']+=t.num_rows;c['bytes']+=t.nbytes;found.update(t.column(3).to_pylist());w.write_batch(t.cast(schema))
            c['mapped_acts']+=len(found)
            if n!=len(found):missing.append((unit,n,len(found)))
    os.replace(tmp,out);log={'part':part,**c,'unbalanced':missing}
    out.with_suffix('.json').write_text(json.dumps(log,indent=1)+'\n');print(part,c,'unbalanced',len(missing),flush=True)

if __name__=='__main__':
    for part in sys.argv[1:] or PARTS:index(part)
