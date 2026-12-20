"""Aggregate reproducible release notes and date-dispute coordinates, no passages."""
from update import *
from pathlib import Path
from contextlib import redirect_stdout
D=T.db();D.sql("set timezone='UTC'")
def q(s):return D.sql(s).fetchall()
def one(s):return q(s)[0]
def table(heading,s):
    qr=D.sql(s);print('### '+heading+'\n');print('| '+' | '.join(qr.columns)+' |');print('|'+'---|'*len(qr.columns))
    for t in qr.fetchall():print('| '+' | '.join('—' if c is None else str(c) for c in t)+' |')
    print()

def generate():
    D.sql("create view e as from 'evidence.parquet'");D.sql("create view v as from 'validation.parquet'")
    D.sql("create view both_sets as select *,'flag' as cohort,false as qa from e union all from v")
    doc=P('INTERFACE.md').read_text();query=doc.split('```sql')[1].split('```')[0].strip().rstrip(';');s=T.read('snapshot.json')
    def stable():return all(s[k]==v for k,v in stat().items())
    if not stable():raise RuntimeError('rerun at stable snapshot')
    D.sql('create temp table offered as '+query)
    assert one('select count(*) from ((select key from offered except all select key from e where eligible) union all (select key from e where eligible except all select key from offered))')==(0,)
    tax=one(f"select count(*) from '{L}' where kind='Dead references' and status='flag' and scope='tax'")[0]
    assert stable()
    n,k,reg,cc,us=one('select count(*),countif(eligible),count(distinct cited) filter(where eligible),count(distinct cc) filter(where eligible),count(distinct (part,unit)) filter(where eligible) from e')
    print('# Dead references: snapshot results — recall test FAILED\n')
    print(f"Frozen {s['frozen']}; ledger {s['size']} bytes, mtime_ns {s['mtime_ns']}.\n")
    print(f'{n:,} unread law keys, {k:,} ({k/n:.3%}) eligible to read; {n-k:,} **not cleared**. {reg:,} distinct targets, {cc} country codes, {us} source units among positives. INTERFACE.md SQL returned exactly these eligible keys and multiplicities at freeze. Excludes {tax} unread tax keys. No change to any ledger status.\n')
    table('Separate tests, not a funnel',"""select cohort,count(*) as n,count(cited) identified,countif(guard_result='keep:clear') guard_keep,countif(guard_result='not-run') not_run,countif(status='not_in_force') date_proved,countif(citing_context='operative') operative,countif(eligible) both_ok from both_sets group by all order by 1""")
    a,b=one("select count(*),countif(eligible) from v where cohort='copy'")
    j,h=one("select count(*),countif(eligible) from v where cohort='rejected'");m,w=one('select count(*),countif(eligible) from v where qa')
    print(f'Full-denominator copy agreement {b}/{a} ({b/a:.3%}); required {(97*a+99)//100}, short {(97*a+99)//100-b}. {h}/{j} rejected and {w}/{m} audit false keys would be admitted. The latter four overlap the ledger; they are not four extra rows. Unknown is a hold, not a finding of error or a substantive rejection.\n')
    table('QA audit99 and audit104',"select cc,cohort,guard_result,citing_context,reason,eligible from v where qa order by cc")
    table('Proof of date',"select date_test,countif(cohort='flag') flags,countif(cohort='copy') copies,countif(cohort='rejected') rejected from both_sets group by all order by 2 desc")
    D.sql("""create temp table disputes as select key,cited,proof,citing_date,date_basis,first_end,end_date,source_url,tree from v join
       (select c,min(eov) as first_end from read_csv('live/*.csv',columns={'c':'varchar','f':'varchar','eiv':'date','eov':'date'}) group by c) t on c=cited
       where cohort='copy' and date_test='end-not-earlier' and date_basis='PL:stan-na' order by key""")
    nf,ne,ccount,mn,mx,nt=one("select count(*),countif(first_end>citing_date),count(distinct cited),min(end_date-citing_date),max(end_date-citing_date),countif(tree='provision') from disputes")
    acts=one("select count(distinct act) from disputes join 'pin.parquet' using(key)")[0]
    print(f'**Date conflicts alone:** {nf} PL copies ({acts} acts, {ccount} CELEX; {nt} aligned provision nodes) have latest official end {mn}–{mx} days after the cited-in unified text; even the earliest end is later for {ne}. See `date-conflicts.tsv`. Unless different citing versions or target evidence can be established, at most {a-nf}/{a} ({(a-nf)/a:.3%}) copies could qualify even with every other test waived. Check for newer versions; do not shift their dates to harvest time.\n')
    D.sql("copy disputes to 'date-conflicts.new' (format csv,header,delimiter '\t')")
    table('Context decisions',"select citing_context,countif(cohort='flag') flags,countif(cohort='copy') copies,countif(cohort='rejected') rejected from both_sets group by all order by 2 desc")
    table('Largest copy holds with date established, shared with rejected or not',"""select reason,countif(cohort='copy') copies,countif(cohort='rejected') rejected from both_sets where not eligible and status='not_in_force' group by all order by 2 desc,reason limit 13""")
    table('Unread: 15 largest hold reasons',"select reason,count(*) n from e where not eligible group by all order by 2 desc,1 limit 15")
    table('Unread by register',"select register,count(*) n,countif(status='not_in_force') proved,countif(eligible) cleared from e group by all order by 2 desc")
    table('Eligible unread by citing date source',"select date_basis,min(citing_date) first_text,max(citing_date) last_text,count(*) n,countif(tree='provision') aligned from e where eligible group by all order by 4 desc,1")
    table('Eligible unread by jurisdiction',"select cc,count(*) n,count(distinct cited) targets,countif(tree='provision') aligned from e where eligible group by all order by 2 desc,1")
    table('Domestic detector and other non-EU keys',"select cohort,count(*) n,countif(register='DILA LEGI') dated_register,countif(reason='collection-series-mismatch') series_error,countif(eligible) admitted from both_sets where detector is distinct from 'eu' group by all order by 1")
    print('Only held-source agreement and text structure are mechanical. Unknowns include missing proof and excluded scope. Eligibility never substitutes for reading. See METHOD.md and INTERFACE.md.')

if __name__=='__main__':
    with open('RESULTS.new','w') as fp,redirect_stdout(fp):generate()
    os.replace('date-conflicts.new','date-conflicts.tsv');os.replace('RESULTS.new','RESULTS.md')
    print('INTERFACE example vs eligible keys OK; ledger stable at comparison')
