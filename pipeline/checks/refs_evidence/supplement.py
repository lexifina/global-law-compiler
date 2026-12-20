"""Second pass on manually screened CELEX titles. Never override a text screen."""
from verify import *
import eu,cache
# Whole enactments on data, transport, licensing, listing, qualifications,
# training, ID documents, electrical equipment, vehicle emissions. English
# category words such as 'individuals' in the abstract, not individual decisions.
more=set('31995L0046 31996L0026 32001L0034 31991L0670 32003R2042 32008F0977 32001R0045 32011L0095 32008R0304 32008R0305 32008R0307 32019R1157 31973L0023 32009R0443 32011R0510'.split())
def collect():
    old=T.read('deps.json');assert deps()==old
    ar=T.read('archive.json');extra=defaultdict(set)
    for f,h in T.read('archive.sha.json').items():
        assert digest(f)==h
        with open(f) as fp:
            for r in csv.DictReader(fp):
                if r['c'] in more:extra[r['c']].add((r['f'],r['eiv'],r['eov']))
    assert set(extra)==more
    ar.update({k:sorted(v) for k,v in extra.items()});T.output('archive.json',dict(sorted(ar.items())))
    eu.retrieve();cache.load();new=deps()
    assert {k for k in new if old[k]!=new[k]}<={'archive.json','cellar.json'}
    T.output('deps.json',new)
def second(ids=more,out="second"):
    more=ids;assert out in ("second","third")
    assert more<=set(cellar) and not verify_sources()
    d=T.db();start=time.monotonic();sources={};stats=Counter()
    # Build from the frozen first pass TSVs, not the verdicts or any later output
    d.sql("""create temp table todos as select p.* exclude(cohort,qa),c.* exclude(key) from 'pin.parquet' p
        left join 'coords.parquet' c using(key) join (select key from read_csv(['body.tsv','trial.tsv'],delim='\t',header=true,all_varchar=true)
             where reason='target-outside-cache') v using(key) where p.detector='eu'""")
    units=d.sql('select part,unit,count(*) from todos group by part,unit order by case part when \'national\' then 1 when \'local\' then 3 else 2 end,3 desc,1,2').fetchall()
    print('units',len(units))
    with open(out+'.tsv.new','w') as fp:
        w=csv.writer(fp,delimiter='\t',lineterminator='\n');w.writerow(fields)
        def emit(x,**kw):
            stats[kw.get('reason') or kw.get('target_issue') or kw.get('citing_context')]+=1
            w.writerow([x['key']]+[kw.get(k) for k in fields[1:]])
        for i,(p,u,n) in enumerate(units):
            if time.monotonic()-start>520:break
            xs=[x for x in T.rows(d.execute('select * from todos where part=? and unit=?',[p,u])) if (x['mark'][2:] if x['mark'] else identify(x['cite'],x['lang'])[0]) in more]
            if not xs:continue
            fs=[T.folder(p,u)/(j+'.parquet') for j in ('acts','provisions','status')]+[BASE/'census'/u/'register.parquet']
            def st():return [(a.stat().st_size,a.stat().st_mtime_ns) if a.exists() else None for a in fs]
            sources[p+'/'+u]=st();before=stats.total();one(d,p,u,xs,emit)
            assert stats.total()-before==len(xs) and sources[p+'/'+u]==st();fp.flush()
            if i<30 or i%50==0:print(i,p,u,len(xs),stats.total(),round(time.monotonic()-start,1))
    print('processed',len(sources),stats.total(),stats);assert not stats['target-outside-cache']
    T.output(out+'-sources.json',sources);os.replace(out+'.tsv.new',out+'.tsv')
if __name__=='__main__':{'collect':collect,'second':second}[sys.argv[1]]()
