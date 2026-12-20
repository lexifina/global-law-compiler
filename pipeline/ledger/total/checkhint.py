from common import put
import alignment_hint as h, duckdb,os,tempfile,random
from pathlib import Path
src=Path('align.py').read_text();root=Path('../total-climb').resolve()
chunk=src[src.index(' # Cross-source joins require'):src.index('if __name__')]
exec('def full(d,files):\n'+chunk)
orig=Path('outcomes.py').read_text().split('d.execute("""')[1].split('"""')[0]
alt=(root/'outcome_hint.sql').read_text()
with tempfile.TemporaryDirectory(dir=root) as temp:
 os.chdir(temp);Path('ledger').mkdir();d=duckdb.connect(config={'threads':1,'memory_limit':'250MB'})
 d.execute("""create table old(part varchar, unit varchar, act varchar, prov varchar, mark varchar,key varchar);
 insert into old values ('p','u','a','x','m','r0'),('p','u','a','x','j','a1'),('p','u','a','x','j','a2'),('p',null,'a','x','m','r2');
 create table raw as select col0 as channel,'p' as part,'u' as unit,'t' as k,col1 as obs,'test' as method,'a' as act,'x' as prov,col2 as mark,'i' as pos,col3 as excluded from (values ('pass','b','m',false),('pass','c','j',false),('pass','d','a',true),('pass','e','m',false),('w8','f','m',false),('pass','g','n',false),('w7','h','n',false));
 copy raw to 'source' (format parquet)""")
 files=['source'];code=[root/'alignment_hint.py']
 def run():
  prep=h.reuse(d,files,code)
  if prep:full(d,files);prep()
  val=[d.execute(q).fetchall() for q in ("from links order by all","from 'ledger/sets.parquet' order by all")]
  d.execute('drop view links; drop table if exists match; drop table if exists bridge');return prep is None,val
 hit,v=run();assert not hit
 assert run()==(True,v)
 d.execute('create or replace table old as from old order by key desc');assert run()==(True,v)
 d.execute("delete from old where key='a2'");hit,v2=run();assert not hit and v2!=v
 # Change the raw file and materialized view in lockstep.
 d.execute("delete from raw where obs='g';copy raw to 'source' (format parquet)")
 hit,v3=run();assert not hit and v3!=v2
 for path in ('sets.parquet','links.parquet','bridge-cache.json'):
  Path('ledger/'+path).write_bytes(b'not valid')
  assert run()==(False,v3)
  assert run()==(True,v3)
 code.append('source');assert run()==(False,v3)
 print('cache miss/hit old order legacy conflict raw change corrupted set/link/metadata code change OK')
 d.execute('create table links(k varchar,key varchar,ambiguous bool);create table existing(key varchar,scope varchar,status varchar)')
 r=random.Random(1729);n=0
 for j in range(20):
  d.execute('delete from links;delete from existing')
  d.executemany('insert into links values (?,?,?)',[(str(r.randrange(10)),r.choice(list('abcdefghi')+[None]),r.choice([None,False,True])) for i in range(500)])
  d.executemany('insert into existing values (?,?,?)',[(k,r.choice(['law','excluded']),r.choice(['copy','official','rejected','lead','flag','once',None])) for k in 'abcdefg'])
  a=sorted(d.execute(orig).fetchall());b=sorted(d.execute(alt).fetchall());assert a==b,(a,b);n+=len(a)
 print('outcomes old vs new equal',n,'group rows on 10000 random links')
