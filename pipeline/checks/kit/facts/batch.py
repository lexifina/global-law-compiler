"""Bounded-memory fact tables; manifest produced only after successful close."""
from pathlib import Path
from collections import Counter
import hashlib,json,os,sys,time,signal
import pyarrow as pa,pyarrow.parquet as pq
from .source import indexed,verify,sha
from .engine import extract,LANG,loadcode

BASE=Path(__file__).parent
TABLES=BASE/'tables';CASES=BASE.parent/'cases'/'data'
STR=pa.string();INT=pa.int64();STRS=pa.list_(STR)
DOC=pa.struct([(k,STR) for k in 'part unit act_id prov_id lang cc file'.split()]+[('start',INT),('end',INT),('sha',STR)])
SCHEMA=pa.schema([('subset',STR),('case_id',STR),('side',STR),('doc',DOC),('start',INT),('end',INT),('raw',STR),('kind',STR),('data',STR),('reasons',STRS),('flags',STRS)])


def version():
    files=sorted([BASE/f for f in ('engine.py','cjk.py','source.py','batch.py','__init__.py','__main__.py')]+list(LANG.glob('*.json')))
    return sha(''.join(f'{sha(f.read_bytes())}  {f.relative_to(BASE)}\n' for f in files).encode())


def records(f):
    for batch in pq.ParquetFile(f).iter_batches(batch_size=256,use_threads=False):yield from batch.to_pylist()


def rows(record,subset):
    if subset in ('unseen','practice-A','final-A','practice-B','final-B'):
        for side in ('doc','second'):
            if not (doc:=record.get(side)):continue
            text=None if subset=='unseen' else record['text' if side=='doc' else 'second_text']
            if text is None and subset!='unseen':raise ValueError('missing packet')
            body,status=verify(doc,text);yield side,doc,body,status
    else:
        doc,body,status=indexed(record);yield 'doc',doc,body,status


def late(*a):raise TimeoutError()


def build(subset):
    start=time.monotonic();c=Counter();kinds=Counter();langs=Counter();loaded=Counter();acts=set();failed=Counter()
    if subset.startswith('constitution-'):f=TABLES/('inventory-'+subset.split('-',1)[1]+'.parquet')
    elif subset.startswith('extra-'):f=TABLES/('inventory-'+subset+'.parquet')
    elif subset in ('unseen','practice-A','practice-B','final-A','final-B'):f=CASES/(subset+'.parquet')
    else:raise ValueError('unknown subset')
    out=TABLES/(subset+'.parquet');tmp=out.with_suffix('.partial');manifest=out.with_suffix('.json');buf=[];ver=version()
    digest=hashlib.file_digest(f.open('rb'),'sha256').hexdigest()
    def flush():
        if buf:w.write_table(pa.Table.from_pylist(buf,schema=SCHEMA));buf.clear()
    prev=signal.signal(signal.SIGALRM,late)
    with pq.ParquetWriter(tmp,SCHEMA,compression='zstd',compression_level=5) as w:
        for record in records(f):
            c['inputs']+=1
            if c['inputs']%5000==0:print(subset,c['inputs'],c['facts'],round(time.monotonic()-start,2),flush=True)
            try:
                for side,doc,text,status in rows(record,subset):
                    c['sides']+=1
                    if text is None:failed[status]+=1;continue
                    if set(doc)!=set(DOC.names) or any(v is None for v in doc.values()):failed['doc_keys']+=1;continue
                    if len(text)>6000000:failed['oversize_slice']+=1;continue
                    if len(text.encode())!=doc['end']-doc['start']:raise AssertionError('length')
                    signal.alarm(15 if len(text)<200000 else 120)
                    try:hits=extract(text,doc=doc)
                    finally:signal.alarm(0)
                    c[status]+=1;c['read']+=1;c['characters']+=len(text);langs[doc['lang']]+=1
                    if not (LANG/(loadcode(doc['lang'])+'.json')).exists():loaded[doc['lang']]+=1
                    acts.add((doc['part'],doc['unit'],doc['act_id']))
                    if not hits:c['zero_hits']+=1
                    for obj in hits:
                        assert 0<=obj['start']<obj['end']<=len(text) and obj['raw']==text[obj['start']:obj['end']]
                        obj.update(subset=subset,case_id=record.get('case_id'),side=side,data=json.dumps(obj['data'],ensure_ascii=False,separators=(',',':')))
                        kinds[obj['kind']]+=1;c['facts']+=1;buf.append(obj)
                        if len(buf)>=16384:flush()
            except (TimeoutError,UnicodeDecodeError,FileNotFoundError) as e:failed[type(e).__name__]+=1
        flush()
    signal.signal(signal.SIGALRM,prev)
    assert ver==version() and pq.ParquetFile(tmp).metadata.num_rows==c['facts']
    info=dict(subset=subset,engine=ver,input_sha=digest,counts=c,failures=failed,acts_read=len(acts),kinds=kinds,languages=langs,no_pack=loaded,seconds=round(time.monotonic()-start,1))
    m=manifest.with_suffix('.meta.partial');m.write_text(json.dumps(info,sort_keys=True,indent=1)+'\n');os.replace(tmp,out);os.replace(m,manifest)
    print(subset,'complete',dict(c),dict(failed),len(acts),info['seconds'],flush=True);return info

if __name__=='__main__':
    for subset in sys.argv[1:]:build(subset)
