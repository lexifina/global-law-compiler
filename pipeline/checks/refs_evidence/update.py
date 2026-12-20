"""Freeze the release population at the most recent stable ledger refresh. No text persisted."""
from scan import *
L=next(iter(T.read('inputs.json')))
def stat():
    s=P(L).stat();return dict(source=L,size=s.st_size,mtime_ns=s.st_mtime_ns)
# Binding includes only the row fields used to determine identity, scope and span.
BIND="sha256(cast(json_array(l.key,l.cc,l.level,l.lang,l.part,l.unit,l.act,l.prov,l.ambiguous,l.detector,l.version,l.words,l.why) as varchar))"
WHERE="""l.kind='Dead references' and l.scope='law' and
   (l.status in ('flag','copy','rejected') or l.key in (select key from 'pin.parquet' where qa))"""
def refresh():
    d=T.db();st=stat();start=datetime.now(timezone.utc).isoformat()
    d.sql(f"""create temp table population as select l.key,l.cc,l.level,l.lang,l.part,l.unit,l.act,l.prov,l.ambiguous,l.detector,l.status as cohort,l.version,
        {BIND} as binding,coalesce(p.qa,false) qa,
        case when p.key is null then 'delta'
            when row(l.cc,l.level,l.lang,l.part,l.unit,l.act,l.prov,l.ambiguous,l.detector) is distinct from
                 row(p.cc,p.level,p.lang,p.part,p.unit,p.act,p.prov,p.ambiguous,p.detector) then 'changed'
            when (p.pos is null and coalesce(c.hint,n.hash) is not null and coalesce(c.hint,n.hash) is distinct from sha256(l.words)) then 'changed'
            else 'pin' end origin,
        case when l.detector='eu' then regexp_extract(l.why,'(?s)^cites (.*), which is (?:repealed|expired) since',1) end as cite,
        sha256(l.words) as hint,length(l.words) as n
        from '{L}' l left join 'pin.parquet' p using(key) left join 'coords.parquet' c using(key) left join 'national_coords.parquet' n using(key) where {WHERE}""")
    assert st==stat() and d.sql('select count(*)=count(distinct key) and countif(qa)=4 from population').fetchall()==[(True,)]
    groups=d.sql('select cohort,origin,count(*) from population group by all order by all').fetchall();print(groups)
    assert not d.sql("select count(*) from population where origin='changed' and detector is distinct from 'eu'").fetchall()[0][0], 'changed coordinates; review'
    todo=d.sql("select part,unit,count(*) from population where origin!='pin' group by all").fetchall()
    with open('delta.new','w') as out:
        w=csv.writer(out,delimiter='\t',lineterminator='\n');w.writerow(fields)
        def emit(x,**kw):w.writerow([x['key']]+[kw.get(k) for k in fields[1:]])
        for p,u,n in todo:
            xs=list(T.rows(d.execute("select * exclude(cohort,qa),null as pos,null as mark,false as conflict from population where origin!='pin' and part=? and unit=?",[p,u])))
            assert len(xs)==n
            for x in xs:
                if not (x['cite'] and len(x['cite'])<=180 and re.search(r'[0-9]+\s*/\s*[0-9]+',x['cite'])):x['cite']=None
            one(d,p,u,xs,emit)
    d.sql("copy (select * exclude(act,prov,cite,hint,n) from population order by key) to 'population.new' (format parquet,compression zstd)")
    assert st==stat();os.replace('population.new','population.parquet');os.replace('delta.new','delta.tsv');T.output('snapshot.json',dict(**st,frozen=start,groups=groups))
if __name__=='__main__':refresh()
