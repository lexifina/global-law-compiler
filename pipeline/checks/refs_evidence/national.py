"""National whole-act targets. Reconstruct the printed identifier before consulting status.
No generalisation from repealed articles to their parent act."""
from scan import *

def lookup():
 d=T.db();L=next(iter(T.read('inputs.json')));d.sql("attach '/data/lint/db/errors.duckdb' as err (read_only)")
 d.sql(f'''create temp table n as select p.key,p.part,p.unit,p.act,p.prov,regexp_extract(why,'(?s)^cites (.*), which is',1) AS dest,sha256(words) as hash,length(words) as size,
 case when contains(why,'this act') then 'article-same-act' when contains(why,'holds only') then 'article-not-act' when contains(why,'which is repealed') then 'check' else 'no-target-act-coordinate' end typ
 from 'pin.parquet' p join '{L}' l using(key,act,prov,part,unit) where p.detector is distinct from 'eu' ''')
 print(d.sql('select typ,count(*) from n group by all').fetchall());info={};coords=[];sig={}
 for k,typ in d.sql('select key,typ from n').fetchall():info[k]={'target_issue':typ if typ!='check' else 'no-register-match'}
 for u, in d.sql("select distinct unit from n where typ='check'").fetchall():
    if u not in ('cz','fr'):continue
    root=T.folder('national',u);ca=root/'citations.parquet';ac=root/'acts.parquet';reg=BASE/'census'/u/'register.parquet';st=root/'status.parquet'
    for path in (reg,reg.with_name('SOURCE.md'),st):sig[str(path)]=hashlib.sha256(path.read_bytes()).hexdigest()
    safe={}
    for act in d.sql(f"select distinct act from n where unit='{u}' and typ='check'").fetchall():
        safe.update(metadata(d,'national',u,setup('national',u),act))
    rows=d.sql(f'''select n.key,n.act,n.hash,n.size,c.raw,c.target_act_id,rg.reg_id,rg.number,rg.year,rg.kind,rg.title,rg.status,rg.in_force_to,rg.official_url,rg.fetched_at,e.status,e.title
    from n join '{ca}' c on c.src_prov_id=n.prov join err.acts e on e.part=n.part and e.unit=n.unit and e.act_id=c.target_act_id
    join '{ac}' a on a.act_id=e.act_id join '{st}' s on s.act_id=e.act_id join '{reg}' rg using(reg_id)
    where n.unit='{u}' and n.typ='check' and (n.dest=e.act_id or n.dest=e.title) and n.act<>e.act_id and c.resolution='resolved'
    and a.status=e.status and s.source='register' and s.match='exact' and s.confidence>=0.98 and s.status=rg.status and s.in_force_to=rg.in_force_to''').fetchall()
    for k,act,h,size,raw,tid,rid,num,y,kind,title,status,end,url,stamp,dbstatus,dbtitle in rows:
        if not safe.get(act) or not title or any(restricted(t) for t in [title,dbtitle or '',raw]):continue
        coords.append((k,raw,size,h))
        if u=='cz':
            # The series is part of the official identifier, not a decoration.
            m=re.search(r'\b(\d+/\d{4}\s+Sb\.)',raw)
            if not m:continue
            printed=norm(m[1]);alt=d.execute(f"select kind,status,in_force_to from '{reg}' where reg_id=?",[printed]).fetchall()
            print('series',printed,alt,'vs',rid,kind,status,end)
            if len(alt)==1 and printed!=rid:info[k]=dict(cited='cz:'+printed,target_issue='collection-series-mismatch')
            continue
        m=re.fullmatch(r'(?i)décret\s+n[°º]\s*(\d{2,4}-\d+)\s+du\s+\d{1,2}\s+\w+\s+(\d{4})',norm(raw))
        if not m or m[1]!=num or int(m[2])!=y or kind!='decree' or not url or not url.endswith('/'+rid):continue
        if status!='repealed' or not iso(end) or not stamp or not iso(stamp[:10]) or iso(stamp[:10])<=iso(end):continue
        assert d.execute(f"select count(*) from '{reg}' where year=? and number=? and kind=?",[y,num,kind]).fetchall()==[(1,)]
        info[k]=dict(cited='fr:'+rid,register='DILA LEGI',register_status='repealed',end_date=end,source_url=url,retrieved=stamp,proof=sig[str(reg)],collection_status=dbstatus)
 print(Counter(x.get('target_issue','dated repeal') for x in info.values()));assert len(set(x[0] for x in coords))==len(coords)
 d.sql('create temp table e(key varchar, raw varchar, size integer, hash varchar)');d.executemany('insert into e values (?,?,?,?)',coords)
 d.sql("copy e to 'national_coords.new' (format parquet)");os.replace('national_coords.new','national_coords.parquet');T.output('national.json',info);T.output('national.sha.json',sig)

if __name__=='__main__':lookup()
