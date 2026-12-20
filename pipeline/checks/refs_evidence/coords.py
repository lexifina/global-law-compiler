import duckdb,json,os
c=duckdb.connect(config={'threads':1,'memory_limit':'1900MB','temp_directory':'./tmp'})
L=next(iter(json.load(open('inputs.json'))));st=os.stat(L).st_mtime_ns
c.sql(f'''create temp table x as select p.key,p.detector,mark,cohort,p.ambiguous,regexp_extract(why,'(?s)^cites (.*), which is (?:repealed|expired) since',1) as cite,
 words from 'pin.parquet' p join '{L}' on p.key=ledger_snapshot.key and p.act=ledger_snapshot.act and p.prov is not distinct from ledger_snapshot.prov and p.part=ledger_snapshot.part and p.unit=ledger_snapshot.unit''');print(c.sql('''select detector,mark is null,ambiguous,count(*),countif(cite<>''),max(length(cite)),countif(cite=words),max(length(words)) from x group by all''').fetchall())
assert c.sql('select count(*)=count(distinct key) and count(*)=(select count(*) from \'pin.parquet\') from x').fetchall()[0][0]
assert os.stat(L).st_mtime_ns==st;print(st)
c.sql('''copy (select key,cite,sha256(words) as hint,length(words) n from x where not ambiguous and length(cite) between 1 and 180 and regexp_matches(cite,'[0-9]+\\s*[/]\\s*[0-9]+')) to 'coords.new' (format parquet,compression zstd)''');print(c.sql("select count(*) from read_parquet('coords.new')").fetchall());os.replace('coords.new','coords.parquet')
