"""Development set from pinned held passages. NOT a fault or case-law corpus."""
import hashlib,json,itertools,collections,copy
from pathlib import Path
import duckdb
from .schema import ROOT,require,canonical,lock,doc,bridge
from .solver import solve

BASE=Path('/data/lint')
OLD=BASE/'work/formal-wave'
FOLD=dict(zip('ro za in pk co pt lt pl ee cz es nl fi fr mx br de ca jp ke'.split(),
 'romania south-africa india pakistan colombia portugal lithuania poland estonia czechia spain netherlands finland france mexico brazil germany canada japan kenya'.split(),strict=True))
LANG=dict(za='en',pk='en',ke='en',ca='en',mx='es',co='es',ee='et',jp='ja',br='pt',cz='cs',**{'in':'en'})
FAMILY={k:f for f,g in [('Romance','pt es fr ro'),('Germanic','en nl de'),('Slavic','pl cs'),('Baltic','lt'),('Finnic','fi et'),('Japonic','ja')] for k in g.split()}
CON={'in':'constitution/art-','za':'constitution/constitution/section-','br':'constituicao/art-',
     'ke':'constitution/sec-','jp':'constitution/1946/art-','pt':'constituicao/artigo-'}
HOURS='ro za in pk co pt lt pl ee cz'.split()
NATION={'mx':'constitucion/1917/constitucion/art-030.md','br':'constituicao/art-012.md',
        'de':'bund/gesetze/stag/0004.md','ca':'C-29/s-003.md','fr':'codes/code-civil/18.md'}

# Each includes a distinct reciprocal pin (not necessarily the same dependency).
# The Boolean is the specified gate only; e.g., an allegation, not entitlement to relief.
LOOPS=[('in',13,368,'Art 13 express exclusion for an amendment made under 368 rather than an ordinary law; text alone, not judicial limits'),
 ('in',134,145,'134(1)(c) route governed by 145(1)(d) appeal rules: certified under 134A versus a sole (a) ground without certification'),
 ('ke',112,113,'113(1) mediation after second House rejection of ordinary county bill versus passage with amendment awaiting reconsideration'),
 ('ke',180,182,'deputy taking vacant governorship counts full term for 180(7): three versus two years to next regular election'),
 ('ke',42,70,'70(1) environmental redress gateway: threatened denial of the 42 right alleged versus no allegation of any listed harm'),
 ('za',42,76,'76(5) seat procedure: bill moving Parliament versus a bill only recognising municipal organisations'),
 ('za',65,76,'76(3)(a) trigger: uniform voting mandates for provincial delegations versus a seat bill only'),
 ('za',163,76,'76(3)(b) trigger: bill providing for organised local government per 163 versus a seat bill only'),
 ('br',62,167,'extraordinary credit exception to 62 budget bar: urgent unforeseen calamity versus planned routine expenditure, other 62 conditions fixed'),
 ('pt',115,232,'115(13) regional route in 232(2): proposal by autonomous regional assembly versus private letter only, otherwise proper regional issue'),
 ('pt',112,227,'112(4) saving for 227(1)(b): eligible relatively reserved matter with versus without assembly authorisation, no (c) path')]
GRANTS=[('in',327,None,'Parliament','electoral rolls','constituency delimitation'),
 ('za',44,None,'National Assembly','constitutional amendment','Schedule 4 law outside Schedule 5'),
 ('ke',94,None,'Parliament','constitutional amendment','county boundary alteration'),
 ('br',22,None,'Union','civil legislation','electoral legislation'),
 ('jp',41,47,'Diet','election districts','voting methods')]


def const(cc,n):return CON[cc]+f'{n:03d}.md'


def indexed(db):
    # Project just named passages, not full corpora. Map 1-based inclusive lines to half-open bytes.
    ev=OLD/'wlform-nation/ev'
    hours=[r for r in json.loads((ev/'hourtest.json').read_text())['rows'] if not r['changed'] and r['cc'] in HOURS]
    ctx=json.loads((ev/'contexts.json').read_text())
    tables={c:(p.split('/',1)[1],h) for c,p,h,_ in map(json.loads,(OLD/'wlform-lean/evidence/tables.jsonl').read_text().splitlines())}
    del tables['br']
    wanted=collections.defaultdict(set); ids=collections.defaultdict(set); found={}
    for cc,p in NATION.items():wanted[cc].add(p)
    for cc,(p,h) in tables.items():wanted[cc].add(p)
    for cc,n,m,*_ in LOOPS+GRANTS:
        for v in (n,m):
            if v:wanted[cc].add(const(cc,v))
    for r in hours:ids[r['cc']].update(r['cites'][:2])
    for cc in sorted(set(ids)|set(wanted)):
        p=BASE/'index'/cc/'provisions.parquet'
        expr=lambda v:'('+','.join('?' for _ in v)+')' if v else '(NULL)'
        query=f'''select file,act_id,prov_id,line_start,line_end,text_sha256 from read_parquet(?)
                  where file in {expr(wanted[cc])} or prov_id in {expr(ids[cc])}'''
        for f,act,i,l,h,sha in db.execute(query,[str(p),*wanted[cc],*ids[cc]]).fetchall():
            path='corpora/'+FOLD[cc]+'-law/'+f
            data=(BASE/path).read_bytes(); lines=data.splitlines(keepends=True)
            require(0<l<=h<=len(lines),str((cc,i,l,h,len(lines))))
            d=doc(dict(part='national',unit=cc,cc=cc,lang=LANG.get(cc,cc),act_id=act,prov_id=i,file=path,
                       start=sum(map(len,lines[:l-1])),end=sum(map(len,lines[:h])),sha=hashlib.sha256(data).hexdigest()))
            key=(cc,i if i in ids[cc] else f)
            require(key not in found,str(('ambiguous',key)))
            found[key]=d
            if i in ids[cc]:require(any(q==i and s==sha for q,t,s in ctx[cc]),'changed '+i)
    for cc,(f,h) in tables.items():require(found[cc,f]['sha']==h,'changed table')
    return hours,found,tables


def group(d,e,t,u,scope,domain,hit,controls,*items):
    """One direct reading and two explicit mutations. Oracle ranges supplied before compilation."""
    a,b=controls
    law=d['prov_id']+(' / '+e['prov_id'] if e else '')
    for j,(rules,hits,flip,why) in enumerate(items):
        def label(x): return any(l<=x<=r for l,r in hits)
        expected=(hits==[domain] if t=='impossible' else bool(hits))
        q=dict(doc=d,second=e,law=law,edition='Held snapshot by byte hashes; legal currency not tested',
               scope=scope+'; '+why,unit=u,domain=domain,template=t,rules=rules,hit=hit,
               decided=[dict(x=x,hit=label(x),basis='Worked boundary, not judgment: '+why+'; expected point hits '+str(hits)) for x in (a,b)],
               twin=dict(rules=items[int(not j)][0],x=flip))
        yield ('plant' if j else 'held'),q,hits,expected


# Reviewed character positions in links.source() text. Select by location, never by gold value.
CAP_POS={'za':(421,762),'in':(424,263),'pk':(392,327),'co':(390,2056),
         'pt':(74,173),'pl':(575,104),'cz':(414,207)}


def at(d,pos,unit,domain=None):
    from links import source
    from facts import extract
    text=source(d)
    kind='limit' if domain else 'number'
    f,=[r for r in extract(text,d['lang'],doc=d) if r['kind']==kind and r['start']==pos]
    require(f['raw']==text[pos:f['end']], 'source mismatch')
    req=dict(fact=f,unit=unit,scale=1)
    if domain:req['domain']=domain
    return bridge(req)['interval' if domain else 'ticks']


def hour_cases(hours,D):
    for v in hours:
        cc=v['cc']; a,b=[D[cc,i] for i in v['cites'][:2]]
        n=v['higher']; require(n==v['lower'] and v['at'][1:3]==[[n,True,True],[n+1,False,False]],'cap')
        via='hand reading'
        if cc in CAP_POS:
            n1,n2=[at(d,pos,'hour') for d,pos in zip((a,b),CAP_POS[cc])]
            require(n1==n==n2,'check extraction')
            n=n1; via='facts number positions '+str(CAP_POS[cc])
        scope=v['scope']+' Only outer hour caps inclusive, same origin, all other duties apart; '+via
        def emit(t,hit,make):
            return group(a,b,t,'hour',scope,[0,n+2],hit,(n,n+1),
              (make(n),[],n+1,f'both caps {n}'),(make(n+1),[[n+1,n+1]],n+1,'plant: B extended by one'),
              (make(n-1),[[n,n]],n,'plant: B shortened by one'))
        yield from emit('limits','Within only one numeric cap',lambda m:dict(a=[[0,n]],b=[[0,m]],mode='either'))
        def clock(m):return dict(period='hour',start=0,include_first=False,excluded_hours=0,amount=m)
        yield from emit('clocks','Only one clock still open',lambda m:dict(a=clock(n),b=clock(m)))
        def rows(m):return [dict(when=[0,m],answer='within',rank=[]),dict(when=[m+1,n+2],answer='over',rank=[])]
        yield from emit('outcomes','Opposed numeric classifications before legal priority',lambda m:dict(order=[],rows=rows(n)+rows(m)))
        yield from group(a,b,'impossible','hour',scope,[0,n+2],'No case within A but over B; point hit means fails this conjunction',(n,n+1),
           (dict(rows=[[0,n],[n+1,n+2]]),[[0,n+2]],n,f'both caps {n}'),
           (dict(rows=[[0,n],[n,n+2]]),[[0,n-1],[n+1,n+2]],n,'plant: B shortened by one'),
           (dict(rows=[[0,n+1],[n+1,n+2]]),[[0,n],[n+2,n+2]],n+1,'plant: A extended by one'))


        # Additional elapsed-hour questions, not alternate meanings of one cap.
        if cc in ('in','pk'):
            def adjusted(excl):return dict(a=dict(clock(n),excluded_hours=2),b=dict(clock(n),excluded_hours=excl))
            yield from group(a,b,'clocks','hour',v['scope']+' Arrest at 0, two necessary hours to the nearest court completed before the end of hour 22, gross elapsed hours, numerical ceiling only; '+via,
                [22,28],'One cap exceeded after the stated travel adjustment',(26,27),
                (adjusted(2),[],25,'both exclude the two necessary hours'),
                (adjusted(0),[[25,26]],25,'plant: B ignores journey'),
                (adjusted(3),[[27,27]],27,'plant: B excludes one extra hour'))
        if cc in ('pl','cz'):
            pos=(682,373) if cc=='pl' else (498,380)
            durations=[at(d,i,'hour') for d,i in zip((a,b),pos)]
            require(durations==[24,24], 'second phase duration')
            def phase(start):return dict(a=dict(clock(durations[0]),start=18),b=dict(clock(durations[1]),start=start))
            phase_scope=('Service of order, no alternative announcement' if cc=='pl' else
                         'Decision after hearing, delivery of person and motion simultaneous')
            yield from group(a,b,'clocks','hour',phase_scope+'; suspect transferred with papers to court 18 hours after detention, second-stage outer caps only; facts positions '+str(pos),
                [19,44],'One second-stage clock exceeded',(42,43),
                (phase(18),[],42,'both start with transfer'),
                (phase(0),[[25,42]],42,'plant: B starts at detention'),
                (phase(19),[[43,43]],43,'plant: B starts one hour later than transfer'))
        # Stated hierarchy as a hypothesis, not a finding about which rule actually governs.
        if cc in ('pl','cz','in','pk'):
            def ranked(m,r1,r2):
                return dict(order=['higher'],rows=[dict(o,rank=[r1]) for o in rows(n)]+[dict(o,rank=[r2]) for o in rows(m)])
            yield from group(a,b,'outcomes','hour',scope+'; assume constitutional classification takes precedence for this comparison only, not a choice-of-law determination',
               [0,n+2],'Two different classifications tied after rank',(n,n+1),
               (ranked(n,1,0),[],n+1,'A outranks B and both classifications agree'),
               (ranked(n+1,1,1),[[n+1,n+1]],n+1,'plant: tie and B extended by one'),
               (ranked(n-1,1,1),[[n,n]],n,'plant: tie and B shortened by one'))


def bands(D,tables):
    # Independent inclusive upper cuts of first four ordinary municipal council bands;
    # 1-based population, not the shifted Nat index used in Six.lean.
    for c,cuts in [('es',[100,250,1000,2000]),('ro',[1500,3000,5000,10000]),('nl',[3000,6000,10000,15000]),
                   ('fi',[5000,20000,50000,100000]),('fr',[99,499,1499,2499])]:
        for l,k,h in [(1,*cuts[:2]),(cuts[1]+1,*cuts[2:])]:
            if c=='fr' and l==1:
                low,cut=at(D[c,tables[c][0]],162,'person',[1,h]); require([l,k]==[low,cut],'French cut')
                k=cut
            def make(i):return dict(rows=[[l,k],[i,h]])
            yield from group(D[c,tables[c][0]],None,'bands','resident',
                'Ordinary municipal council size table (minimum in Finland), applicable population in this window, no special regimes',
                [l,h],'Not exactly one population row',(k,k+1),
                (make(k+1),[],k+1,f'adjacent at {k} and {k+1}'),
                (make(k+2),[[k+1,k+1]],k+1,'plant: later row starts one late'),
                (make(k),[[k,k]],k,'plant: later row starts one early'))


def nationality(D):
    for c,z in itertools.product(('mx','br'),('de','fr','ca')):
        scope=(f'Hypothetical 2026 birth, married parents not in service of any country; father Spanish only; x=2 if born on land in {c} else 0 in Madrid, plus 1 if '
               f'birth mother solely {z} born there a citizen and raised there for twenty years, else Spanish only; two clauses only')
        for mode,x in [('both',3),('neither',0)]:
            def make(a,b):return dict(a=a,b=b,mode=mode)
            aa=[[2,3]]; bb=[[1,1],[3,3]]
            ma=[[2,2]] if x else [[0,0],[2,3]]
            mb=[[1,1]] if x else [[0,1],[3,3]]
            yield from group(D[c,NATION[c]],D[z,NATION[z]],'countries','scenario',scope,[0,3],
                mode+' of these two grants (not a status determination)',(0,3),
                (make(aa,bb),[[x,x]],x,'place A and parent B'),
                (make(ma,bb),[],x,f'plant: reverse territorial result at {x}'),
                (make(aa,mb),[],x,f'plant: reverse descent result at {x}'))


def power(D):
    for c,n,m,actor,*topics in GRANTS:
        for topic in topics:
            def make(names):return dict(acts=[dict(actor=name,when=[i,i]) for i,name in enumerate(names)],
                                        grants=[dict(actor=actor,when=[0,1])])
            outsider='private association'
            s=f'{topic}, all other conditions met, only the named head of competence for {actor}, no delegation; x=0 body itself, 1 unaffiliated private association'
            yield from group(D[c,const(c,n)],D[c,const(c,m)] if m else None,'power','proposal',s,[0,1],
                'An actor outside the direct grant',(0,1),
                (make([actor,outsider]),[[1,1]],1,'direct authority only'),
                (make([actor,actor]),[],1,'plant: both acts attributed to grantee'),
                (make([outsider,outsider]),[[0,1]],0,'plant: neither act attributed to grantee'))


def loops(D):
    for c,n,m,s in LOOPS:
        a,b=D[c,const(c,n)],D[c,const(c,m)]
        def route(u,v):
            return dict(entries=[dict(when=[0,0],to='A'),dict(when=[1,1],to='B')],
                        nodes=dict(A='b_pin',B='a_pin',b_pin=u,a_pin=v))
        yield from group(a,b,'chain','direction',f'{s}; 0 follow A citation to B and 1 the converse; stop at cited text, not further dependencies',
            [0,1],'Directed pin without a textual endpoint',(0,1),
            (route('live','live'),[],0,'both passages present'),(route('dead','live'),[[0,0]],0,'plant: B target deleted'),
            (route('live','B'),[[1,1]],1,'plant: A target just redirects to B'))
        def ret(pos,neg,op):return dict(steps=[dict(yes=pos,no=neg,otherwise=op),dict(yes=[],no=[],otherwise='copy')])
        yield from group(a,b,'circle','scenario',f'{s}; 1 first scenario, 0 alternative; test just that gate on the apparent return, not an assertion of circular law',
            [0,1],'Return has no unique Boolean solution',(0,1),
            (ret([[1,1]],[[0,0]],'copy'),[],0,'gate independently settled on each scenario'),
            (ret([[1,1]],[],'copy'),[[0,0]],0,'plant: remove negative anchor, copy answer'),
            (ret([],[[0,0]],'invert'),[[1,1]],1,'plant: replace positive anchor by negation of answer'))


def linked_chain():
    from links import pairs,source
    # An article with separate numbered limbs: test the two levels, not the validity of reliance.
    r=next(l for l in pairs('powers','es') if l['doc']['prov_id'].endswith('1996-1069#dfvigesimaprimera')
           and l['second'] and l['second']['prov_id'].endswith('31229#art:149') and l['doc']['start']==911)
    a=bridge(dict(link=r)); d,e=a['doc'],a['second']
    require('149.1.8' in source(d) and source(e).startswith('8.ª Legislación civil'),'unexpected citation')
    def path(top,limb):return dict(entries=[dict(when=[0,0],to='article'),dict(when=[1,1],to='limb')],
         nodes=dict(article=top,limb=limb))
    yield from group(d,e,'chain','level','Spanish final provision; index maps 149 (0) and text contains 1 item 8 (1), not whether it confers power',
        [0,1],'Cited level has no endpoint',(0,1),
        (path('live','live'),[],1,'article and limb present'),(path('live','dead'),[[1,1]],1,'plant: limb removed'),
        (path('dead','dead'),[[0,1]],0,'plant: article removed'))


def cases(db):
    hours,D,tables=indexed(db)
    yield from hour_cases(hours,D)
    yield from bands(D,tables)
    yield from nationality(D)
    yield from power(D)
    yield from loops(D)
    yield from linked_chain()


def evaluate(questions):
    rows=[]
    for split,q,hits,expected in questions:
        record=lock(q); out=solve(record)
        actual=out['status']; d=q['doc']; e=q['second']; o=out.get('original',{})
        rows.append(dict(split=split,template=q['template'],doc=d,second=e,family=FAMILY[d['lang']],
                  expected=expected,point_gold=canonical(hits),status=actual,
                  matches=actual==('hit' if expected else 'clear') and hits==o.get('ranges',{}).get('hit') and out.get('twin_caught',False),
                  ms=out['ms'],queries=out['queries'],locked=canonical(record),answer=canonical(out)))
    return rows


def write(rows):
    import pyarrow as pa,pyarrow.parquet as pq
    from links import source
    refs_now={canonical(r[k]) for r in rows for k in ('doc','second') if r[k]}
    for ref in refs_now:require(bool(source(json.loads(ref)).strip()),'empty text')
    print('links.source checked',len(refs_now))
    require(len({json.loads(r['locked'])['id'] for r in rows})==len(rows),'duplicate')
    output=ROOT/'study.parquet'; tmp=output.with_suffix('.parquet.new')
    if output.exists():
        before=pq.read_table(output,columns=['doc','second'],use_threads=False).to_pylist()
        def refs(items):return {canonical(r[k]) for r in items for k in ('doc','second') if r[k]}
        require(refs(before)<=refs(rows),'old source changed; review before replacing')
    pq.write_table(pa.Table.from_pylist(rows),tmp,compression='zstd')
    tmp.replace(output)


def report(db):
    db.execute('create or replace temp table s as select * from read_parquet(?)',[str(ROOT/'study.parquet')])
    for row in db.execute('''with loc as (
       select template,count(distinct cc) n from (select template,doc.cc cc from s union all select template,second.cc cc from s) group by template)
       select template,count(*) filter(split='held'), count(*) filter(split='plant'),
        max(n),count(*) filter(not matches),round(median(ms),1),round(quantile_cont(ms,.95),1)
        from s join loc using(template) group by template order by template''').fetchall(): print(*row)
    for row in db.execute('''select family,split,count(*),count(*) filter(expected),count(*) filter(status='hit'),
        count(*) filter(expected and status='hit'), count(*) filter(not matches)
        from s group by family, split order by family,split''').fetchall(): print(*row)
    print(db.execute('''select (select count(distinct d) from (select doc.file d from s union all select second.file d from s)),count(*),sum(queries),sum(matches),median(ms),max(ms), quantile_cont(ms,.95) from s''').fetchall())
    for row in db.execute('select template,status,answer from s where not matches limit 3').fetchall():print(row[:2],row[2][:450])
    require(not db.execute('select * from s where not matches limit 1').fetchall(),'see saved rows')


if __name__=='__main__':
    db=duckdb.connect(config={'threads':2})
    write(evaluate(list(cases(db))))
    report(db)
