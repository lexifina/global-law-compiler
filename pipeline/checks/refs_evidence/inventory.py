"""Independent census by source, target and decision for this release. No titles or excerpts."""
from verify import *

d=T.db()
def rows(q):return d.sql(q).fetchall()
d.sql("create temp view allsets as select *,'flag' cohort,false qa from 'evidence.parquet' union all from 'validation.parquet'")
cols=','.join(d.sql("from 'population.parquet' limit 0").columns)
for x,y in [('allsets',"'population.parquet'"),("'population.parquet'",'allsets')]:
    assert not rows(f'select {cols} from {x} except all select {cols} from {y} limit 1')
assert not rows('select key from allsets group by key having count(*)<>1 limit 1')
counts='''count(*) n, count(cited) identified, count(proof) with_receipt,
countif(guard_result='keep:clear') guard_keep,countif(guard_result='not-run') guard_not_run,
countif(status='not_in_force') proved,countif(citing_context='operative') operative,
countif(citing_context='unknown') unsettled,countif(eligible) eligible,countif(not eligible) held,countif(qa) qa_n'''
ref=rows(f'select cohort,{counts} from allsets group by all order by cohort')
print('baseline',ref)
for name,dims in [('COUNTRY.tsv','cc,part,unit,detector'),('TARGETS.parquet','detector,cited'),('HOLDS.tsv','detector,reason,date_test,citing_context')]:
    q=f'select cohort,{dims},{counts} from allsets group by all order by all'
    sums=','.join('sum('+s+')' for s in d.sql(q+' limit 0').columns[1+len(dims.split(',')):])
    par=name.endswith('parquet');opt='format parquet,compression zstd' if par else "format csv,delimiter '\\t',header true"
    d.sql(f"copy ({q}) to '{name}.new' ({opt})")
    f=f"read_parquet('{name}.new')" if par else f"read_csv('{name}.new',delim='\\t',header=true)"
    assert rows(f'select cohort,{sums} from {f} group by cohort order by cohort')==ref
    assert not rows(f'select n from {f} where eligible+held<>n or eligible>operative or eligible>proved')
    print(name,rows(f'select count(*) from {f}')[0][0],'groups; totals match')
    os.replace(name+'.new',name)
print('country codes, units, targets, tree on eligible',rows("select count(distinct cc),count(distinct (part,unit)),count(distinct cited),countif(tree is not null and eligible) from allsets where cohort='flag'"))
print('counters by family',rows("select detector,count(*),countif(eligible),countif(status='not_in_force') from allsets where cohort='flag' group by all"))
