"""Eight audited kind/language pairs in the flag/law/nonambiguous snapshot. Count independently;
no policy filter, no sending, no materialised passages. See unread_pairs.json for
file generations. Memory is bounded by unit (large joins spill under ./tmp).
"""
from test_guards import *
from datetime import datetime,timezone
from functools import lru_cache
S=C.defaultdict(C.Counter)
drops=C.Counter()
zero=time.time()
def now():return datetime.now(timezone.utc).isoformat()
@lru_cache(4096)
def bad(s):return metadata(s)
@lru_cache(4096)
def private(s):return restricted(s)
@lru_cache(4096)
def fmt(u,file,url,q):return G.origin(dict(unit=u,file=file,url=url,quality=q))

def test(r,x,t):
    r['tested']+=1
    r[fmt(x['unit'],x['file'],x['url'],x['quality'])]+=1
    hit=False
    for f in G.GUARDS:
        act,why=f(x,t)
        if act=='drop':r[f.__name__]+=1;hit=True;drops[why]+=1
    r['union' if hit else 'keep']+=1

def one(d,rows,p,u):
    root=folder(p,u);f=root/'provisions.parquet';ac=root/'acts.parquet'
    if not f.is_file() or not ac.is_file():
        for x,r in rows:r['index']+=1
        return
    acts=list({x['act'] for x,r in rows})
    try:
        titles=d.execute('select act_id,title from read_parquet(?) where act_id in (select unnest(?))',[str(ac),acts]).fetchall()
        counts=C.Counter(a for a,t in titles)
        safe={a for a,t in titles if counts[a]==1 and t and not private(t)}
        del titles,counts
    except duckdb.Error:
        for x,r in rows:r['index']+=1
        return
    sel=C.defaultdict(list)
    for x,r in rows:
        if x['act'] in safe:sel[x['act'],x['prov']].append((x,r))
        else:r['scope']+=1
    if not sel:return
    # SQL join on the wanted coordinates only. Detect nonunique entries before
    # scoring them. Never load clip/title/author lists into output tables.
    aa,bb=map(list,zip(*sel))
    try:
        q=d.execute('''select act_id,prov_id,file,quality,text,count(*) over(partition by act_id,prov_id)
            from read_parquet(?) join (select unnest(?) act_id,unnest(?) prov_id) using(act_id,prov_id)''',[str(f),aa,bb])
        while batch:=q.fetchmany(128):
            for a0,b0,file,q0,t,n in batch:
                xs=sel.pop((a0,b0),None)
                if not xs:continue
                if n!=1 or not t:
                    for x,r in xs:r['index']+=1
                    continue
                if not file or bad(file) or uid(file)==FILE or (len(t)==0 or uid(t)==TEXT):
                    for x,r in xs:r['scope']+=1
                    continue
                flagfp=None; seq=None
                for x,r in xs:
                    k=x['kind'];x['file']=file;x['quality']=q0
                    if x['pos'] and k!='List numbering':
                        if not loc(x,t):r['unlocated']+=1;continue
                        if not flagfp:
                            flagfp=hashlib.blake2b(('\0'.join([x['cc'] or '',x['level'] or '',x['lang'] or '',a0,b0 or '',t])).encode(),digest_size=16).hexdigest()
                        if flagfp!=x['pos'][:32]:r['fp']+=1;continue
                    elif k!='List numbering':
                        if k not in ('Repeated word','Numbers and dates') or not loc(x,t):r['unlocated']+=1;continue
                    a,b=G.span(x,t) or (0,0)
                    if b-a>5000 or private(t[max(0,a-145):b+145]):r['scope']+=1;continue
                    if k=='List numbering':
                        o=fmt(u,file,x['url'],q0)
                        if o not in ('pdf','ocr'):r['tested']+=1;r[o]+=1;r['keep']+=1;continue
                        if seq is None:seq=G.margin(x,t)
                        r[o]+=1;r['tested']+=1
                        if seq[0]=='drop':r['union']+=1;r['margin']+=1;drops[seq[1]]+=1
                        else:r['keep']+=1
                    else:test(r,x,t)
    except duckdb.Error as e:print('index error',type(e).__name__,len(sel),flush=True)
    for xs in sel.values():
        for x,r in xs:r['index']+=1

FIELDS='n scope index unlocated fp tested pdf ocr digital unknown margin gazette brackets references union keep'.split()
def save(final):
    total=sum(S.values(),C.Counter());print('counts',round(time.time()-zero),total,flush=True)
    assert total['n']==sum(total[v] for v in 'scope index unlocated fp tested'.split())
    
    with open('unread_pairs.csv.new','w') as f:
        w=csv.writer(f);w.writerow(['kind','lang']+FIELDS)
        for (k,l),r in sorted(S.items()):
            assert r['tested']==r['keep']+r['union']==sum(r[v] for v in ['pdf','ocr','digital','unknown'])
            w.writerow([k,l]+[r[v] for v in FIELDS])
    P('unread_pairs.csv.new').replace('unread_pairs.csv')
    output('unread_pairs.json',dict(complete=final,units=i+1,prefix=prefix,start=start,finish=now(),snapshot=files,totals=total,reasons=drops,rows=len(S)))
if __name__=='__main__':
    start=now();d=db();q=db();q.execute("set memory_limit='6400MB'");no=excludes(d)
    files={str(p):[p.stat().st_size,p.stat().st_mtime_ns] for p in [L,P('../ledger/identity.parquet'),P('../ledger/links.parquet')]}
    prefix=None;offset=0;expected=C.Counter();seen=C.Counter()
    if sys.argv[1:]==['--resume']:
        prefix=read('unread_pairs.json');assert not prefix['complete'] and files[str(L)]==prefix['snapshot'][str(L)]
        offset=prefix.get('units',4001)
        if 'units' not in prefix:assert prefix['totals']['n']==350283
        with open('unread_pairs.csv') as f:
            for r in csv.DictReader(f):
                key=r['kind'],r['lang'];S[key].update({k:int(r[k]) for k in FIELDS});expected[key]=int(r['n'])
        assert sum(S.values(),C.Counter())==C.Counter(prefix['totals'])
        drops.update(prefix['reasons']);print('resume at',offset,expected,flush=True)
    else:assert len(sys.argv)==1
    print(start,files,flush=True)
    # Use a single statement while sources are pinned; no later re-query of moving ledger.
    cur=q.execute(f'''with pos as (
      select coalesce(i.key,l.key) key0,min(l.pos) as pos from '../ledger/links.parquet' l
        left join (select * from '../ledger/identity.parquet' where key<>source) i on l.key=i.source
        where l.channel='pass' and not l.ambiguous and not l.excluded and l.k in ('dup','par','eu','num')
        group by 1 having min(l.pos)=max(l.pos))
     select x.key,cc,level,lang,act,prov,part,unit,kind,url,pos,
     case when pos is null and kind in ('Repeated word','Numbers and dates') then why end why,
     case when pos is null and kind='Dead references' then words end words
     from '{L}' x left join pos on x.key=pos.key0
     where scope='law' and status='flag' and not ambiguous and (kind,lang) in {PAIRS}
     order by part,unit''')
    assert all(P(k).stat().st_mtime_ns==v[1] for k,v in files.items()),'shift during plan'
    print('sorted',time.time()-zero,flush=True)
    for i,((p,u),group) in enumerate(itertools.groupby(rows(cur),lambda x:(x['part'],x['unit']))):
        if i<offset:
            seen.update((x['kind'],x['lang']) for x in group)
            continue
        if i==offset:assert expected==seen
        pending=[]
        for x in group:
            k=x['kind'];r=S[k,x['lang'] or '(unlabelled)'];r['n']+=1
            if (x['cc'],x['act']) in STOPACT or x['key'] in no or bad(x['act']) or bad(x['url'] or ''):
                r['scope']+=1;continue
            if k=='Dead references' and not x['pos'] and len(x['words'] or '')>55:
                if private(x['words']):r['scope']+=1;continue
                x.update(file='',quality='');test(r,x,x['words']);continue
            if not x['pos'] and k!='List numbering' and not x['why']:r['unlocated']+=1;continue
            pending.append((x,r))
        if pending:one(d,pending,p,u)
        if i%100==0:save(False)
    q.close();d.close();save(True)
