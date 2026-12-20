"""Join two independent tests on the re-located span. No verdict-based inference."""
from update import T,P,stat,os,cellar,datetime,timezone,hashlib,sys
CONSOLIDATED=('HU:NJT-state','consolidation:record_to','PL:stan-na','RT:consolidated','CVDR:consolidated','PISRS:consolidated','JLIB:consolidated')
OFFICIAL='https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:'
# For as-published inputs a lower bound on the date alone does not establish
# which consolidation the source is using. End day itself is never enough.
DATED=f"""case when guard_result is null or cited is null or register is null or proof is null or source_url is null or retrieved is null then 'no-proof'
     when register_status is distinct from 'ended' and register_status is distinct from 'repealed' then 'status-unsettled'
     when end_date is null or end_date>=cast(retrieved as date) then 'no-past-end'
     when register='EU CELLAR' and year(end_date)<try_cast(substr(cited,2,4) as int) then 'check-year'
     when citing_date is null or date_basis is null or date_basis not in {CONSOLIDATED} or citing_date>cast(retrieved as date) then 'no-text-date'
     when end_date>=citing_date then 'end-not-earlier'
     when reason in ('citing-version','citing-date','provision-version') then 'version-unsettled'
     else 'established' end"""
def registries(d):
    d.sql('create temp table reg(ident varchar,cited varchar,register varchar,register_status varchar,end_date date,source_url varchar,retrieved timestamptz,proof varchar,collection_status varchar,issue varchar)')
    rows=[('eu/'+c,c,'EU CELLAR',v['register_status'],v['end_date'],OFFICIAL+c,v['retrieved'],v['proof'],None,None) for c,v in cellar.items()]
    for k,v in T.read('national.json').items():
        rows.append(('nat/'+k,)+tuple(v.get(f) for f in 'cited register register_status end_date source_url retrieved proof collection_status target_issue'.split()))
    d.execute('insert into reg select '+','.join('unnest(?)' for _ in rows[0]),list(map(list,zip(*rows))))
    assert d.sql('select count(*)=count(distinct ident) from reg').fetchall()==[(True,)]

def assemble(test=False):
    s=T.read('snapshot.json');d=T.db();d.sql("set timezone='UTC'");registries(d)
    if test:files=['trial.tsv'];filt="cohort<>'flag' and origin='pin'"
    else:
        assert 'Counter(' in P('body3.log').read_text() and not P('body.tsv.new').exists()
        files=['body.tsv','trial.tsv'];filt='true'
    d.sql(f"create temp view initial_core as select * from read_csv({files},delim='\t',all_varchar=true,header=true)")
    supplements=[p+'.tsv' for p in ('second','third') if P(p+'.tsv').exists()]
    if not test and supplements:
        d.sql(f"create temp view addition as select * from read_csv({supplements},delim='\t',all_varchar=true,header=true)")
        chk=d.sql("""select count(*),count(distinct key),countif(i.reason='target-outside-cache')
             from addition a left join initial_core i using(key)""").fetchall()[0]
        print('rescored,unique,from outside-cache',chk);assert len(set(chk))==1
        d.sql('create temp view core as select i.* from initial_core i anti join addition a using(key) union all by name select * from addition')
    else:d.sql('create temp view core as from initial_core')
    if not test:
        extra='core'
        if P('hu-core.tsv').exists():
            d.sql("create temp view hucore as from read_csv('hu-core.tsv',delim='\t',all_varchar=true,header=true)")
            facts=d.sql("""select count(*),count(distinct h.key),countif(h.date_basis='HU:NJT-state' and h.citing_date=f.state_date
                and c.target=h.target and c.a=h.a and c.b=h.b and c.guard_result=h.guard_result and c.date_basis='year-lower-bound'
                and p.part='national' and p.unit='hu' and p.cohort='flag' and p.lang='hu' and h.citing_context<>'operative')
                from hucore h left join core c using(key) left join 'pin.parquet' p using(key)
                left join read_csv('HU-DATES.tsv',delim='\t',all_varchar=true,header=true) f using(key)""").fetchall()[0]
            print('NJT evidence, unique, matched',facts);assert facts[0] and len(set(facts))==1
            d.sql('create temp view withhu as select c.* from core c anti join hucore h using(key) union all by name select * from hucore')
            extra='withhu'
        d.sql(f"create temp view current_in as select c.* from {extra} c join 'population.parquet' p using(key) where p.origin='pin' union all select * from read_csv('delta.tsv',delim='\t',all_varchar=true,header=true)")
    else:d.sql('create temp view current_in as from core')
    d.sql(f"""create temp table combined as
        with r as (select * from current_in),
        raw as (select p.*, cast(r.citing_date as date) citing_date,r.date_basis,cast(r.a as int) a,cast(r.b as int) b,r.tree,
                   coalesce(r.citing_context,'unknown') as citing_context,r.context_basis,r.guard_result,r.reason,
                   z.* exclude(ident,issue),coalesce(r.target_issue,z.issue) as issue
             from 'population.parquet' p join r using(key) left join reg z
               on z.ident=(case when p.detector='eu' then 'eu/'||r.target else 'nat/'||p.key end) and r.guard_result is not null
             where {filt}),
        dates as (select *, {DATED} as date_test from raw),
        statuses as (select *,case when date_test='established' then 'not_in_force' else 'unknown' end as status,
                    coalesce(guard_result='keep:clear' and citing_context='operative' and issue is null and reason is null and not ambiguous,false) as operative
               from dates)
        select key,cited,register,status,end_date,source_url,retrieved,citing_context,coalesce(guard_result,'not-run') guard_result,
             status='not_in_force' and operative as eligible,
             coalesce(issue,reason,case when date_test!='established' then date_test end,
                     case when not operative then coalesce(context_basis,'unsettled-context') else 'evidence-only' end) as reason,
             register_status,proof,collection_status,citing_date,date_basis,date_test,context_basis,tree,a,b,
             cc,part,unit,lang,level,detector,ambiguous,version,binding,origin,cohort,qa
         from statuses""")
    assert d.sql(f"select count(*)=count(distinct key) and count(*)=(select count(*) from 'population.parquet' where {filt}) from combined").fetchall()==[(True,)]
    print(d.sql("select cohort,count(*),countif(status='not_in_force'),countif(citing_context='operative'),countif(eligible),countif(guard_result='not-run') from combined group by all order by all").fetchall())
    print(d.sql("select cc,cohort,citing_context,guard_result,reason,eligible from combined where qa order by 1").fetchall())
    assert not d.sql("select key from combined where eligible and (cohort='rejected' or qa)").fetchall()
    assert not d.sql("select key from combined where eligible is distinct from (status='not_in_force' and citing_context='operative')").fetchall()
    for f,cond,exclude in [('validation',"cohort<>'flag'",''),('evidence',"cohort='flag'",'exclude(cohort,qa)')]:
        if f=='evidence' and test:continue
        d.sql(f"copy (select * {exclude} from combined where {cond} order by key) to '{f}.new' (format parquet,compression zstd)")
        os.replace(f+'.new',f+'.parquet')
    print('frozen',s['frozen'],'ledger-still-current',s['mtime_ns']==stat()['mtime_ns'])
if __name__=='__main__':assemble('--test' in sys.argv)
