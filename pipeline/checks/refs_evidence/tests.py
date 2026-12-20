"""Offline cross-checks. An abstention never counts as confirmation."""
from assemble import DATED
from update import *
from eu import EP
import effect

def require(d,q):
    assert not d.sql('select 1 from ('+q+') limit 1').fetchall(),q

def unit_tests(d):
    # Operative words in the body vs the same citation at a non-body location.
    x={'lang':'en'}; ref='Regulation (EC) No 111/2001'
    valid='The operator shall process the request in accordance with Article 3 of '+ref+'.'
    def check(context,text=valid,path=['art:4'],node=None,heading=None):
        a=text.index(ref);b=a+len(ref)
        r=classify(x,text,a,b,path,None,heading,[],'ok',node,'Processing requests')
        assert r['citing_context']==context,(context,r)
        if context=='operative':assert r['guard_result']=='keep:clear' and not effect.effect(x,'Processing requests',text,a,b)
    check('operative');check('operative',node='provision');check('title',node='heading')
    check('annex',node='annex');check('annex',path=['sch:1','art:4'])
    check('unknown',node='note');check('unknown',node='changed');check('unknown',path=[])
    check('recital',text='Whereas '+valid);check('transitional',heading='Transitional provisions')
    check('continuation',text=ref+' shall continue to be applicable to requests received.')
    check('unknown',heading='List of sources',node='note')
    assert identify(ref,'en')[0] is None or identify(ref,'en')[0]=='32001R0111'
    assert identify('Regulation (EU) 2016/679','en')==('32016R0679',None)
    # Register last day, missing dates, status conflict, unsupported date provenance.
    d.sql('''create temp table boundary as select 'keep:clear' guard_result,'id' cited,'reg' register,'proof' proof,'url' source_url,
       '2026-12-17'::date retrieved,'2025-12-31'::date end_date,* from (values
       ('2026-01-01'::date,'ended','PL:stan-na',NULL,'established'),
       ('2025-12-31'::date,'ended','PL:stan-na',NULL,'end-not-earlier'),
       ('2024-12-31'::date,'repealed','consolidation:record_to',NULL,'end-not-earlier'),
       ('2026-01-01'::date,'conflict','PL:stan-na',NULL,'status-unsettled'),
       ('2026-01-01'::date,'ended','enacted',NULL,'no-text-date'),
       ('2026-01-01'::date,'ended','PL:stan-na','provision-version','version-unsettled'),
       ('2026-12-18'::date,'ended','PL:stan-na',NULL,'no-text-date'),
       (NULL,'ended','PL:stan-na',NULL,'no-text-date')) a(citing_date,register_status,date_basis,reason,expected)''')
    require(d,f'select * from boundary where ({DATED}) is distinct from expected')
    print('12 contexts, 2 identity, 8 date cases OK')
    from safeguards import location
    for lang,f,t,expect in [('en','Schedules/a.md','Interpretation','location-file'),
        ('en','a.md','Ordinance 2020–2022','year-range'),
        ('en','a.md','Directive 98/37/EC','potential-list'),
        ('it','a.md','\nNote agli articoli:\nRichiamo','publication-note'),
        ('pt','a.md','O regulamento que altera a portaria','amendment-or-description'),
        ('sk','a.md','Predpis, ktorým sa mení','amendment-or-note'),
        ('fr','a.md','Conformément aux dispositions du règlement',None)]:
        here=location(dict(lang=lang),f,t,len(t),len(t))
        assert (here[1] if here else None)==expect
    print('7 additional location tests OK')

def sources(d):
    for file in ('archive.sha.json','national.sha.json'):
        for path,h in T.read(file).items():
            with open(path,'rb') as fp:assert hashlib.file_digest(fp,'sha256').hexdigest()==h
    # Reconstruct register assertions from the receipts, not the assembled CELEX map.
    checks=[];times=[];asked=set()
    for receipt in LIVE.glob('*.json'):
        j=T.read(receipt);f=receipt.with_suffix('.csv');assert j['url']==EP
        assert receipt.stem==j['sha256']==hashlib.sha256(f.read_bytes()).hexdigest()
        assert not asked.intersection(j['asked']);asked.update(j['asked'])
        assert len(j['asked'])<=160 and all(('"'+c+'"^^xsd:string') in j['query'] for c in j['asked'])
        times.append(datetime.fromisoformat(j['at']).timestamp())
        for row in csv.DictReader(f.open()):
            assert row['c'] in j['asked']
            checks.append((row['c'],row['f'],row['eiv'] or None,row['eov'] or None,j['at'],j['sha256']))
    t=sorted(times);delta=min(b-a for a,b in zip(t,t[1:]));assert delta>=1.0
    print('hashes OK; receipts',len(t),'CELEX',len(asked),'min gap',round(delta,3))
    d.sql('create temp table live(c varchar,f varchar,eiv date,eov date,stamp timestamptz,h varchar)')
    d.execute('insert into live select '+','.join('unnest(?)' for _ in checks[0]),list(map(list,zip(*checks))))
    d.sql('''create temp view settled as select c, max(eov) lastday,h,stamp from live group by c,h,stamp
      having count(*)=countif(f='0' and eov is not null and eov < '9999-12-31') and coalesce(max(eiv)<=max(eov),true)''')
    d.sql("""create temp view held as select c,max(try_cast(eov as date)) lastday
      from read_csv('/data/lint/ref/eu/raw/cellar/acts-*.csv',all_varchar=true,header=true)
      group by c having count(*)=countif(f='0' and try_cast(eov as date) is not null)""")
    require(d,"""select 1 from allrows r left join settled s on r.cited=s.c and r.proof=s.h and r.retrieved=s.stamp and r.end_date=s.lastday
        left join held o on r.cited=o.c and r.end_date=o.lastday
        where r.status='not_in_force' and detector='eu' and (s.c is null or o.c is null or register!='EU CELLAR'
          or source_url!='https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:'||cited)""")
    reg='/data/lint/census/fr/register.parquet';h=T.read('national.sha.json')[reg]
    require(d,f"""select 1 from allrows r left join '{reg}' n on 'fr:'||reg_id=cited and n.status='repealed' and n.in_force_to=r.end_date
        and n.fetched_at::timestamptz=r.retrieved and n.official_url=r.source_url and proof='{h}'
        where r.status='not_in_force' and detector is distinct from 'eu' and (reg_id is null or register!='DILA LEGI')""")
    require(d,"select 1 from allrows where status='not_in_force' and detector='eu' and year(end_date)<substr(cited,2,4)::int")
    print('EU and national end dates, source URL, SHA, timestamp OK')
    print('Distinct CELEX returned, missing, check-year rows:',d.sql('select count(distinct c) from live').fetchall()[0][0],len(asked-set(row[0] for row in checks)),d.sql("select count(*) from allrows where date_test='check-year'").fetchall()[0][0])
    print('validation by date:',d.sql("select date_test,count(*) from allrows where cohort='copy' group by all order by 2 desc").fetchall())
    # Contrary date evidence: check *earliest* end too, using raw receipts.
    print('PL copies with later end (last / even earliest), acts, targets, range in days:',d.sql("""
        select count(*),countif(firstday>citing_date),count(distinct act),count(distinct cited),min(end_date-citing_date),max(end_date-citing_date)
        from allrows x join 'pin.parquet' p using(key) join (select c,min(eov) as firstday from live group by c) t on x.cited=t.c
        where x.cohort='copy' and date_test='end-not-earlier' and date_basis='PL:stan-na'""").fetchall())

def compare(d):
    d.sql("""create view allrows as select *,'flag' as cohort,false as qa from 'evidence.parquet'
                              union all select * from 'validation.parquet'""")
    require(d,'select key from allrows group by key having count(*)<>1 or key is null')
    require(d,"""select 1 from 'population.parquet' p full join allrows r using(key,cohort,binding,qa) where p.key is null or r.key is null""")
    snap=T.read('snapshot.json')
    if all(snap[k]==v for k,v in stat().items()):
        require(d,f"""select 1 from (select l.key, l.status as cohort, {BIND} as binding from '{L}' l where {WHERE}) l
           full join allrows e using(key,binding,cohort) where e.key is null or l.key is null""")
        assert all(snap[k]==v for k,v in stat().items());print('ledger snapshot keys/cohorts/bindings OK')
    else:print('snapshot has advanced: population.parquet only')
    require(d,"""select 1 from allrows where citing_context is null or status is null or guard_result is null or eligible is null or reason is null
        or citing_context not in ('operative','title','annex','recital','transitional','continuation','unknown')
        or status not in ('not_in_force','unknown') or (status='not_in_force') is distinct from (date_test='established')
        or eligible is distinct from (status='not_in_force' and citing_context='operative')
        or (status='not_in_force' and (citing_date is null or retrieved is null or end_date is null or register is null
             or cited is null or proof is null or source_url is null or not end_date<citing_date or citing_date>retrieved::date))
        or (eligible and (cc='eu' or part not in ('national','nat2','local','sub') or a is null or b<=a or b is null
             or ambiguous is distinct from false or guard_result<>'keep:clear' or context_basis not like 'numbered-body%+dependency'
             or reason<>'evidence-only' or coalesce(tree,'provision')!='provision' or cohort='rejected' or qa))""")
    require(d,"""select 1 from allrows r join 'pin.parquet' p using(key) where r.cited is not null and p.mark is not null and 'e:'||cited!=mark""")
    for field in ['copy','rejected','qa']:
        cond='qa' if field=='qa' else "cohort='"+field+"'"
        n,k=d.sql('select count(*),countif(eligible) from allrows where '+cond).fetchall()[0]
        print(field,n,k,'eligible',round(k*100/n,3),'%')
        if field=='copy':
            accepted=(100*k>=97*n)
            print('confirmed >=97%', 'PASS' if k/n>=.97 else 'FAIL', 'short by',max(0,(97*n+99)//100-k))
        else:assert n and not k
    keys=[r['id'] for n in (99,104) for r in csv.DictReader(open(f'../../qa/audit{n}/audit.tsv'),delimiter='\t') if r['check']=='Dead references' and r['verdict']=='not_real']
    assert len(keys)==4 and sorted(keys)==sorted(k for k, in d.sql('select key from allrows where qa').fetchall())
    print(d.sql('select cc,cohort,reason,guard_result from allrows where qa order by 1').fetchall())
    print('schema, policy, QA identities OK')
    return accepted

if __name__=='__main__':
    d=T.db();d.sql("set timezone='UTC'");unit_tests(d)
    if '--trial' in sys.argv:d.sql("create view allrows as from 'validation.parquet'")
    else:accepted=compare(d)
    sources(d)
    if '--trial' not in sys.argv and not accepted:sys.exit(2)
