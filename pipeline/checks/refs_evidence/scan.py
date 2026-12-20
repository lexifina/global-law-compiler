"""One physical scan per unit. No text, names, paths or clip material in output."""
from context import *
from collections import defaultdict,Counter
import duckdb
ids=set(T.read('eu-index.json'));cellar=T.read('cellar.json')
@lru_cache(64000)
def identify(raw,lang):
    # Re-read the actual printed citation. Never choose between official hits
    # on the strength of the alert's mark or any status/date field.
    hits=E.find(raw,lang or '',False)
    for h in hits:
        if h.get('kind')=='regulation' and len(h.get('a',''))==4 and 2015<=int(h['a'])<=2026 and h.get('has_no') and f"3{h['a']}R{int(h['b']):04d}" in ids and f"3{h['b']}R{h['a']}" in ids:return None,'number-order' 
        if h.get('kind')=='regulation' and len(h.get('a',''))==4 and 2015<=int(h['a'])<=2026 and not (1952<=int(h['b'])<=2014 and h.get('has_no') and f"3{h['b']}R{h['a']}" in ids):h['has_no']=False
    sols={c for h in hits if h['start']==0 and h['end']==len(raw) for c in cand(h) if c in ids}
    if len(sols)!=1:return None,'ambiguous-target' if sols else 'no-unique-parse'
    return next(iter(sols)),None

def locate(x,t):
    if x['pos']:
        fp,i,j=x['pos'].split(':');a,b=int(i),int(j)
        if not 0<=a<b<=len(t) or b-a>240:return None,'offset'
        parts=[x[k] or '' for k in ['cc','level','lang','act','prov']]+[t]
        if hashlib.blake2b(('\0'.join(parts)).encode(),digest_size=16).hexdigest()!=fp:return None,'fingerprint'
        return (a,b),None
    raw=x.get('cite');n=x.get('n')
    if not raw or not n or n>500:return None,'no-span'
    ii=[m.start() for m in re.finditer(re.escape(raw),t)]
    
    if not ii or len(ii)>350:return None,'no-exact-span'
    ok=[]
    for a in ii:
        if x['detector']!='eu':
            from lawlint.detectors.refs import _quote
            from types import SimpleNamespace
            excerpt=_quote(t,SimpleNamespace(start=a,end=a+len(raw)))
            if x['hint'] in (T.digest(excerpt.strip()),T.digest(excerpt)):ok.append((a,a+len(raw)))
            continue
        lo=t.rfind('\n',0,a)+1;hi=t.find('\n',a);hi=len(t) if hi<0 else hi
        i,j=(lo,hi) if hi-lo<=300 else (max(lo,a-150),max(lo,a-150)+300)
        if x['hint'] in (T.digest(t[i:j].strip()),T.digest(t[i:j])):ok.append((a,a+len(raw)))
    return (ok[0],None) if len(ok)==1 else (None,'multiple')

@lru_cache(8192)
def badfile(file):return not file or T.metadata(file) or T.uid(file)==T.FILE
@lru_cache(8192)
def screened(s):return restricted(s)

def scan(x,state,actdata,file,qual,t,path,label,h,ctx,lo,hi,start,end):
    dt,basis,block,title=actdata
    span,err=locate(x,t)
    if not span:return dict(reason=err)
    a,b=span
    if screened(t[max(0,a-205):b+205]):return dict(reason='scope-window')
    r=dict(citing_date=dt,date_basis=basis,a=a,b=b)
    if x['detector']=='eu':
        c,err=identify(t[a:b],x['lang']);m=x['mark']
        if not err and m and 'e:'+c!=m:err='identity-conflict';c=None
        if not err and c not in cellar:return dict(reason='target-outside-cache')
        if c:r['target']=c
        if err:r['target_issue']=err
        if c and not any(h.get('kind') in letters or h['form']=='celex' for h in E.find(t[a:b],x['lang'] or '',False)):
            r.pop('target',None);r['target_issue']='no-act-kind'
    node=ast(state,file,t,a,b,lo,hi)
    r['tree']=node
    r.update(classify(x,t,a,b,path,label,h,ctx,qual,node,title))
    if r['citing_context']=='operative':
        from safeguards import location
        why=location(x,file,t,a,b)
        if why:r.update(citing_context=why[0],context_basis=why[1])
    if dt and ((iso(start) and iso(start)>dt) or (iso(end) and iso(end)<dt)):block='provision-version'
    if r['citing_context']=='operative' and not block:
        if basis in ('year-lower-bound','effective-from','enacted','SI:original'):block='original-only'
        elif r.get('target_issue'):block='unsettled-identity'
        else:
            import effect
            block=effect.effect(x,title,t,a,b)
        if not block:r['context_basis']+='+dependency'
    if block:
        r['reason']=block
        if r['citing_context']=='operative':r.update(citing_context='unknown',context_basis=block)
    return r

def metadata(d,p,u,state,acts):
    root=T.folder(p,u);ac=root/'acts.parquet';s=root/'status.parquet';reg=BASE/'census'/u/'register.parquet';out={};seen=set()
    vals='a.act_id,a.title,corpus_path,year,date_enacted,a.in_force_from,a.in_force_to,a.status,a.history';src='';extra='null,null,null'
    if p=='national' and s.is_file():
        src=f"left join '{s}' s on a.act_id=s.act_id";extra='s.status,s.in_force_to,null'
        if reg.is_file():
            src+=f" left join '{reg}' rg on s.reg_id=rg.reg_id and s.match in ('exact','number_year') and s.source='register' and s.confidence>=0.94"
            vals=vals.replace(',year,',',a.year,');extra='s.status,s.in_force_to,rg.title'
    rows=d.execute(f"select {vals},{extra} from read_parquet(?) a {src} where a.act_id in (select unnest(?))",[str(ac),list(acts)]).fetchall()
    for act,title,path,y,dt,st,end,status,history,rs,re_,rt in rows:
        if act in seen:out[act]=None;continue
        seen.add(act)
        
        if u=='je' and not rt:rs=None
        out[act]=actmeta(state,u,act,title or rt,path,y,dt,st,end,status,history,rs,re_)
    return out

def one(d,p,u,xs,emit):
    root=T.folder(p,u);ac=root/'acts.parquet';f=root/'provisions.parquet';sel=defaultdict(list)
    for x in xs:
        if p not in ('national','nat2','sub','local') or x['cc']=='eu':emit(x,reason='outside-national-law')
        elif x['ambiguous'] or x['conflict']:emit(x,reason='ambiguous')
        elif x['key']==T.STOP or (x['cc'],x['act']) in T.STOPACT:emit(x,reason='scope-hold')
        elif x['detector']!='eu' and not x['cite']:emit(x,reason='no-target-act-coordinate')
        elif not f.exists() or not ac.exists():emit(x,reason='index-unavailable')
        else:sel[x['act'],x['prov']].append(x)
    if not sel:return
    state=setup(p,u);acts=metadata(d,p,u,state,{a for a,b in sel})
    for k in list(sel):
        if not acts.get(k[0]):
            for x in sel.pop(k):emit(x,reason='scope-or-no-title')
    if not sel:return
    aa,bb=map(list,zip(*sel))
    q=d.execute('''select act_id,prov_id,file,quality,text,path,label_raw,heading,context,line_start,line_end,in_force_from,in_force_to,count(*) over(partition by act_id,prov_id)
            from read_parquet(?) join (select unnest(?) act_id,unnest(?) prov_id) using(act_id,prov_id)''',[str(f),aa,bb])
    while batch:=q.fetchmany(64):
        for act,prov,file,qual,t,*extra,n in batch:
            group=sel.pop((act,prov),[])
            if n!=1 or not t:r=dict(reason='provision-not-unique')
            elif badfile(file) or T.uid(t)==T.TEXT:r=dict(reason='scope-file')
            else:r=None
            for x in group:emit(x,**(r or scan(x,state,acts[act],file,qual,t,*extra)))
    for xs in sel.values():
        for x in xs:emit(x,reason='provision-missing')
fields='key target target_issue citing_date date_basis a b tree citing_context context_basis guard_result reason'.split()
def run(test):
    mode='trial' if test else 'body';d=T.db();start=time.time();filt="cohort<>'flag'" if test else "cohort='flag'";inputs={}
    d.sql(f"create temp table todos as select p.* exclude(cohort,qa),c.* exclude(key) from 'pin.parquet' p left join 'coords.parquet' c using(key) where {filt}")
    if P('national_coords.parquet').exists():d.sql('''update todos set cite=n.raw,n=n.size,hint=n.hash from 'national_coords.parquet' n where n.key=todos.key''')
    units=d.sql("select part,unit,count(*) from todos group by all order by 3 desc,1,2").fetchall();print(mode,len(units))
    f=mode+'.tsv';stats=Counter()
    with open(f+'.new','w') as fp:
        w=csv.writer(fp,delimiter='\t',lineterminator='\n');w.writerow(fields)
        def emit(x,**kw):
            stats[kw.get('reason') or kw.get('target_issue') or kw.get('citing_context')]+=1
            w.writerow([x['key']]+[kw.get(k) for k in fields[1:]])
        for i,(p,u,n) in enumerate(units):
            xs=list(T.rows(d.execute('select * from todos where part=? and unit=?',[p,u])))
            fs=[T.folder(p,u)/(j+'.parquet') for j in ('acts','provisions','status')]
            fs.append(BASE/'census'/u/'register.parquet')
            def st():return [(a.stat().st_size,a.stat().st_mtime_ns) if a.exists() else None for a in fs]
            inputs[p+'/'+u]=st();before=stats.total()
            try:one(d,p,u,xs,emit)
            except Exception as e:
                print('unit error',p,u,type(e).__name__);raise
            assert stats.total()-before==n and inputs[p+'/'+u]==st()
            if i<30 or i%100==0:print(i,p,u,n,stats.total(),round(time.time()-start,1))
    print(stats);T.output(mode+'-sources.json',inputs);os.replace(f+'.new',f)
if __name__=='__main__':run(sys.argv[1]=='test')
