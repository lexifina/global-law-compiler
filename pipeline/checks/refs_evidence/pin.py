"""Pin coordinates only. Never infer CELEX from the verdict or successor field."""
from pathlib import Path as P
import duckdb,json,csv,hashlib,os
D=duckdb.connect(config={'threads':2,'memory_limit':'2600MB','temp_directory':'./tmp','preserve_insertion_order':'false'})
L='../../waves/coverage/ledger_snapshot.parquet'
files=[L,'../ledger/links.parquet','../ledger/identity.parquet']
def stat(): return {f:(P(f).stat().st_size,P(f).stat().st_mtime_ns) for f in files}
st=stat()
qa=[r['id'] for n in (99,104) for r in csv.DictReader(open(f'../../qa/audit{n}/audit.tsv'),delimiter='\t') if r['check']=='Dead references' and r['verdict']=='not_real']
assert len(qa)==4
D.execute(f'''create temp table t as select key,cc,level,lang,part,unit,act,prov,ambiguous,detector,status as cohort,
key in (select unnest(?)) as qa from '{L}' where scope='law' and kind='Dead references'
and (status in ('flag','copy','rejected') or key in (select unnest(?)))''',[qa,qa]);
D.sql("""create temp table loc as with obs as (select coalesce(i.key,l.key) key0,l.pos,l.mark,l.act,l.prov,l.part,l.unit,l.channel,l.ambiguous,l.excluded from '../ledger/links.parquet' l
left join (select * from '../ledger/identity.parquet' where key<>source) i on l.key=i.source where l.k='eu')
select key0,min(mark) mark,min(pos) filter(where channel='pass') pos,
 count(distinct mark)>1 or count(distinct pos) filter(where channel='pass')>1 as conflict
from obs join t on t.key=key0 and t.act=obs.act and t.prov=obs.prov and t.part=obs.part and t.unit=obs.unit
where not obs.excluded and not obs.ambiguous group by key0""")
D.sql('''copy (select t.*,mark,pos,conflict from t left join loc on key=key0 order by part,unit,act,prov,key) to 'pin.new' (format parquet,compression zstd)''');assert st==stat()
D.sql("create view v as from read_parquet('pin.new')")
print(D.sql('select cohort,detector,count(*),count(mark),count(pos),countif(conflict),countif(qa) from v group by all').fetchall());print(D.sql('select left(mark,2),count(*) from v group by all order by 2 desc limit 5').fetchall())
print(D.sql('select cc,cohort,mark,pos from v where qa').fetchall());print(D.sql("select cc,unit,count(*) from v where detector='refs' group by all").fetchall());
assert D.sql('select count(*)=count(distinct key) from v').fetchall()[0][0]
os.replace('pin.new','pin.parquet');P('inputs.json').write_text(json.dumps(st,indent=2))
