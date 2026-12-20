"""Offline release audit. Reads the actual indexed texts again only for eligible rows;
never writes text or names. No network, never reads verdict fields for verification."""
from update import *
import effect,safeguards
from collections import Counter

def digest(f):
    with open(f,'rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()

def deps():
    paths=['../guards/guards.py','../guards/test_guards.py','../scope.re','../../total-climb/private08.py',
           E.__file__,'/data/lint/engine/lawlint/detectors/refs.py','../../total-climb/hold08.sha']
    paths+=['pin.parquet','coords.parquet','national_coords.parquet','national.json','archive.json','archive.sha.json','national.sha.json','cellar.json','eu-index.json']
    paths+=[u+'.gz' for u in TREES]+[q+'.py' for q in 'scan trees source scope extra effect safeguards context eu cache national'.split()]
    return {f:digest(f) for f in paths}

def verify_sources(trialonly=False):
    assert T.read('deps.json')==deps(), 'code, pin or guard dependency changed'
    counts=Counter();different=set()
    for pref in ['trial'] if trialonly else ['trial','body']+[p for p in ('second','third') if P(p+'-sources.json').is_file()]:
        for partunit,was in T.read(pref+'-sources.json').items():
            p,u=partunit.split('/',1);ac=T.folder(p,u);fs=[ac/(q+'.parquet') for q in ['acts','provisions','status']]+[BASE/'census'/u/'register.parquet']
            counts[pref]+=1
            if [([f.stat().st_size,f.stat().st_mtime_ns] if f.is_file() else None) for f in fs]!=was:different.add(partunit)
    print('source stat units',dict(counts),'changed',len(different),sorted(different)[:8]);return different

def coordinates(d,trial):
    d.sql("create temp view release as from 'validation.parquet'"+('' if trial else " union all select *, 'flag' cohort,false qa from 'evidence.parquet'"))
    d.sql('''create temp table ck as select r.*,p.act,p.prov,p.pos,p.mark,coalesce(c.cite,n.raw) printed,coalesce(c.hint,n.hash) sha
        from release r left join 'pin.parquet' p using(key) left join 'coords.parquet' c using(key) left join 'national_coords.parquet' n using(key)
        where eligible''')
    assert not d.sql("select key from ck where origin!='pin' or act is null or prov is null").fetchall(),'review new positives'
    cnt=d.sql('select count(*),count(distinct key),count(distinct (part,unit,act,prov)) from ck').fetchall()[0];print('eligible,unique,provisions',cnt);assert cnt[0]==cnt[1]
    return cnt[0]

def check(d):
    def query(q):return d.sql(q).fetchall()
    seen=Counter();audit=Counter();evidence={}
    for p,u,n in query('select part,unit,count(*) from ck group by all order by 3 desc'):
        path=T.folder(p,u); state=setup(p,u);base,_,_,cut,basis=state
        inf=path/'META.json';f=path/'provisions.parquet'
        record=base/'corpus.json';m=T.read(inf)
        evidence[p+'/'+u]=dict(meta=digest(inf),corpus=digest(record) if record.is_file() else None,commit=m.get('corpus_commit'),
                                cutoff=cut,basis=basis,n=n)
        acts=set(x[0] for x in d.execute('select act from ck where part=? and unit=?',[p,u]).fetchall())
        meta=metadata(d,p,u,state,acts);k=0
        # Push down (act,prov) restriction. Reselect start and end as well as body.
        q=d.execute(f'''select ck.*,v.text,v.file,v.path,v.label_raw,v.heading,v.context,v.quality,v.line_start,v.line_end,v.in_force_from,v.in_force_to
            from '{f}' v join ck on v.act_id=ck.act and v.prov_id=ck.prov where part=? and unit=?''',[p,u]);keys=set()
        for x in T.rows(q):
            k+=1;t=x['text'];a,b=x['a'],x['b'];ref=t[a:b];lang=x['lang']
            assert ref and 0<=a<b<=len(t) and x['key'] not in keys;keys.add(x['key'])
            assert x['quality']=='ok' and not restricted(t[max(a-205,0):b+205]) and not badfile(x['file'])
            assert (x['cc'],x['act']) not in T.STOPACT and x['key']!=T.STOP and T.uid(t)!=T.TEXT
            if x['pos']:
                h=hashlib.blake2b(digest_size=16)
                for name in ('cc','level','lang','act','prov'):h.update((x[name] or '').encode()+b'\0')
                h.update(t.encode());assert x['pos']==f'{h.hexdigest()}:{a}:{b}'
                assert 'e:'+x['cited']==x['mark'];audit['coordinate']+=1
            else:
                assert x['printed']==ref
                if x['detector']=='eu':
                    left=t[:a].rfind('\n')+1;line=t[left:].split('\n',1)[0]
                    if len(line)>300:
                        i=max(a-150,left);line=t[i:i+300]
                    assert any(hashlib.sha256(y.encode()).hexdigest()==x['sha'] for y in (line,line.strip()))
                audit['legacy']+=1
            if x['detector']=='eu':
                c=x['cited'];assert re.fullmatch(r'3(?:19|20)\d\d[LRDF]\d{4}',c)
                # Independent simple printed-number and year check; no detector regex or why.
                nums=[int(w) for w in re.findall('[0-9]+',ref)]
                yr,no=int(c[1:5]),int(c[-4:]);assert c in ref or (no in nums and (yr in nums or yr%100 in nums))
            else:
                assert x['cited'].startswith('fr:');audit['domestic']+=1
            node=ast(state,x['file'],t,a,b,x['line_start'],x['line_end'])
            assert node==x['tree'] and node in (None,'provision')
            if node:audit['tree']+=1
            assert G.references({'kind':'Dead references','a':a,'b':b},t)==('keep','clear')
            assert meta[x['act']];dt,how,block,title=meta[x['act']]
            assert not block and dt==str(x['citing_date']) and how==x['date_basis']
            assert not iso(x['in_force_from']) or x['in_force_from']<=dt
            assert not iso(x['in_force_to']) or x['in_force_to']>=dt
            assert str(x['end_date'])<dt<=str(x['retrieved'].date())
            if how=='PL:stan-na':assert ('stan na '+dt) in pre(base,x['act']+'/README.md')
            else:assert cut==dt and basis==how
            assert classify(x,t,a,b,x['path'],x['label_raw'],x['heading'],x['context'],x['quality'],node,title)['citing_context']=='operative'
            assert not effect.effect(x,title,t,a,b) and not safeguards.location(x,x['file'],t,a,b)
            seen[x['cohort']]+=1
        assert k==n,(p,u,k,n)
    print('replay',dict(seen),dict(audit),'units',len(evidence))
    return sum(seen.values()),evidence
if __name__=='__main__':
    trial='--trial' in sys.argv
    changes=verify_sources(trial)
    d=T.db();d.sql("set timezone='UTC'");n=coordinates(d,trial)
    for p,u in d.sql('select distinct part,unit from ck').fetchall():assert p+'/'+u not in changes,'eligible source stale'
    k,e=check(d);assert n==k
    if not trial:
        if not P('release-sources.json').exists():T.output('release-sources.json',e)
        else:assert T.read('release-sources.json')==e
