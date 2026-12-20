"""Supplemental development checks. Shared import, distinct locks. No candidate input."""
import re, time, subprocess, sys
from pathlib import Path
import pyarrow as pa, pyarrow.parquet as pq
from .study import const, LOOPS, BASE, FOLD, LANG, FAMILY, duckdb
from .schema import ROOT, require, canonical, loads, doc
from .proof import LEAN_COMMIT, statement, proof_lock, describe


def passages():
    from links import source
    D={}
    for r in pq.read_table(ROOT/'study.parquet',columns=['split','template','doc','second']).to_pylist():
        if r['split']!='held': continue
        for i,d in enumerate((r['doc'],r['second'])):
            if not d:continue
            cc=d['cc']; D[cc,d['file'].split('/',2)[2]]=d
            D.setdefault((cc,r['template'],i),d)
    with duckdb.connect(config={'threads':2}) as db:
        for cc,n,h in [('ke',122,'bc253190afc9cda21b6b75e16a9aa3cd0398771c13474d764d7986f3e4237e3d'),
                       ('jp',56,'cbcd8c58d1f8f5963580e55c43d884b88a38041a3716be2458b875918357e234'),
                       ('in',100,'1feed7fec7a750da5e55dca355af55202ed5ccc81d700a89132ef2affaff1c74')]:
            f=const(cc,n); p=BASE/'index'/cc/'provisions.parquet'
            (a,i,l,u),=db.execute('select act_id,prov_id,line_start,line_end from read_parquet(?) where file=?',[str(p),f]).fetchall()
            file='corpora/'+FOLD[cc]+'-law/'+f; lines=(BASE/file).read_bytes().splitlines(keepends=True)
            D[cc,f]=doc(dict(cc=cc,part='national',unit=cc,lang=LANG[cc],file=file,act_id=a,prov_id=i,
                       start=sum(map(len,lines[:l-1])),end=sum(map(len,lines[:u])),sha=h))
    for d in {v['file']:v for v in D.values()}.values():require(source(d),'source')
    return D


# Positive predicate; independent worked controls. These are not judicial holdings.
TESTS={
 'bands':('population minus one','Exactly one row for each nonnegative index',[[0,None]],[[1,None]]),
 'calendar':('day','Valid proleptic Gregorian date',[2000,2,29],[1900,2,29]),
 'weekday':('day','Gregorian weekday matches (Monday zero)',[1970,1,1,3],[1970,1,1,2]),
 'circle':('Boolean','Return has just one fixed point',[False,False],[True,False]),
 'reference':('article','Each target has a live textual endpoint',dict(tree=[[1,True]],targets=[1]),dict(tree=[[1,False]],targets=[1])),
 'numbering':('label','No gap or duplicate from start',[3,[3,4]],[3,[3,5]]),
 'majority':('vote','Strict majority of stated denominator',[3,4,True],[2,4,True])}


def group(t,d,s,x,y,z,e=None,answers=(True,False,False)):
    unit,hit,pos,neg=TESTS[t]
    def claim(v,b):return dict(test=t,data=v,expected=b)
    controls=[dict(case=claim(v,b),basis='Worked example: '+hit+' is '+str(b)) for v,b in [(pos,True),(neg,False)]]
    for i,(data,b) in enumerate(zip((x,y,z),answers,strict=True)):
        q=dict(doc=d,second=e,law=d['prov_id']+(' / '+e['prov_id'] if e else ''),
               edition='Held snapshot identified by byte hashes; no force test',unit=unit,
               scope=s+('; plant '+str(i)+' changes input, not source' if i else ''),hit=hit,
               claim=claim(data,b),decided=controls)
        yield ('plant' if i else 'held'),proof_lock(q)


def cases(D):
    for c,dates in [('es',[(2011,1,28,4),(1986,1,20,0)]),('fr',[(2013,5,17,4)]),
          ('de',[(1999,6,21,0),(1999,12,31,4)]),('pk',[(1975,2,13,3)]),
          ('ca',[(1977,2,14,0),(1977,2,15,1),(1947,1,1,2),(2009,4,17,4)])]:
        d=D[c,'countries',1] if c in ('de','ca') else D[c,'limits' if c=='pk' else 'bands',0]
        for y,m,k,w in dates:
            s=f'Printed date or note {y}-{m}-{k}, not local adoption or commencement'; day=[y,m,k]
            yield from group('calendar',d,s,day,[y,m,0],[y,m,32])
            yield from group('weekday',d,s,day+[w],day+[(w+1)%7],day+[(w-1)%7])
    for c,cuts in [('es',[100,250,1000,2000,5000,10000,20000,50000,100000]),
                  ('ro',[1500,3000,5000,10000,20000,50000,100000,200000,400000]),
                  ('nl',[3000,6000,10000,15000,20000,25000,30000,35000,40000,45000,50000,60000,70000,80000,100000,200000]),
                  ('fi',[5000,20000,50000,100000,250000,500000]),
                  ('fr',[99,499,1499,2499,3499,4999,9999,19999,29999,39999,49999,59999,79999,99999,149999,199999,249999,299999])]:
        for name,v in [('full',cuts),('first two grouped versus rest',[cuts[1]])]:
            def rows(delta):return [[0,v[0]]]+[[a+(0 if j else delta),b] for j,(a,b) in enumerate(zip(v,v[1:]+[None]))]
            s='Ordinary municipal council table (Finnish minimum); one tail, no special regimes or seat counts; '+name
            yield from group('bands',D[c,'bands',0],s,rows(0),rows(1),rows(-1))
    for c,n,m,s in LOOPS:
        d,e=D[c,const(c,n)],D[c,const(c,m)]
        yield from group('circle',d,s+'; external yes in first scenario only, test gate not logical dependency',
                         [True,True],[False,True],[True,False],e)
        def pair(a,b):return dict(tree=[[n,a],[m,b]],targets=[m,n])
        yield from group('reference',d,'Reciprocal article numbers within act; body text only, not applicability',
                         pair(True,True),pair(False,True),pair(True,False),e)
    for c,sets in [('in',[(13,4),(368,5)]),('ke',[(113,4),(180,8)]),('za',[(42,6),(76,6)]),
                   ('br',[(62,12),(167,7)]),('pt',[(115,13),(112,8)])]:
        for n,k in sets:
            def labels(i):return [1,list(range(1,k))+[k+i]]
            yield from group('numbering',D[c,const(c,n)],'Visible numeric siblings within article',labels(0),labels(-1),labels(1))
    for c,n,v,total,b,s in [('pk',10,2,3,True,'Federal review board Explanation II'),
                     ('pk',10,1,3,False,'Provincial review board Explanation II'),
                     ('in',368,273,545,True,'(2) total membership limb only'),('in',145,3,5,True,'(5) judges present at hearing'),
                     ('za',76,201,400,True,'(5)(a) seat bill, Assembly members'),
                     ('za',76,200,400,False,'(5)(b)(i) seat bill, Assembly members'),
                     ('br',167,41,81,True,'III absolute majority exception, full membership'),
                     ('ke',122,100,201,False,'(1) ordinary question, eligible voting members only'),
                     ('jp',56,151,301,True,'(2) ordinary question, members present'),
                     ('in',100,100,201,False,'(1) ordinary votes cast excluding Speaker')]:
        d=D[c,'limits',0] if c=='pk' else D[c,const(c,n)]
        yield from group('majority',d,s+'; hypothetical votes before casting vote, quorum and other conditions assumed',
                        [v,total,True],[0,total,True],[total,total,True],answers=(b,False,True))


def block(i,case,locked):
    statement_text,actual,meaning,via=statement(case)
    require(actual==case['expected'],'Python disagreement: '+canonical(case))
    proof=f'exact ({via}).mp done{i}' if actual else f'''intro ok
  have bad := ({via}).mpr ok
  rw [done{i}] at bad
  contradiction'''
    return f'''run_elab do logInfo m!"begin{i}:{{← IO.monoNanosNow}}"
def goal{i} : Prop := {locked['asked']}
theorem done{i} : {statement_text} := by decide
def expect{i} : Prop := {locked['meaning']}
theorem cert{i} : {meaning} := by
  {proof}
run_elab do
  let .defnInfo goal ← getConstInfo ``goal{i} | throwError "missing goal"
  let th ← getConstInfo ``done{i}
  let .defnInfo expected ← getConstInfo ``expect{i} | throwError "missing meaning"
  let cert ← getConstInfo ``cert{i}
  unless goal.value == th.type && expected.value == cert.type do throwError "wrong statement"
  logInfo m!"end{i}:{{← IO.monoNanosNow}}"
'''


def run(samples,seconds=180):
    lean=['nice',str(Path.home()/'.elan/bin/lean')]
    version=subprocess.run(lean+['--version'],capture_output=True,text=True,timeout=15,cwd=ROOT,check=True)
    require(LEAN_COMMIT in version.stdout,'Lean version')
    lines=['import Lean',(ROOT/'Core.lean').read_text(),'set_option Elab.async false',
           'set_option maxRecDepth 8192','set_option maxHeartbeats 4000000','open Lean Elab Command']
    rows=[]; controls=set()
    for i,(split,record) in enumerate(samples):
        q=record['question']; d=q['doc']; a=q['claim']; t=a['test']; fixed=record['statements']
        for item,f in zip(q['decided'],fixed[1:],strict=True):
            key=canonical([item,f])
            if key not in controls:
                controls.add(key); lines.append(block('C'+str(len(controls)),item['case'],f))
        lines.append(block(i,a,fixed[0]))
        rows.append(dict(split=split,test=t,doc=d,second=q['second'],family=FAMILY[d['lang']],expected=a['expected'],
                       actual=statement(a)[1],locked=canonical(record),readback=describe(q,statement(a)[1])))
    start=time.monotonic()
    try:
        result=subprocess.run(lean+['-j','2','--stdin'],input='\n'.join(lines),capture_output=True,
                              text=True,timeout=seconds,cwd=ROOT)
    except subprocess.TimeoutExpired:raise RuntimeError('Unknown: Lean timed out') from None
    wall=time.monotonic()-start; out=result.stdout+result.stderr
    if result.returncode or any(s in out for s in ('warning:','sorryAx','error:')):
        print('\n'.join(l for l in out.splitlines() if 'error:' in l or 'warning:' in l)[:1200],file=sys.stderr)
        raise RuntimeError('Unknown: Lean did not certify batch')
    marks=re.findall(r'^(begin|end)(C?\d+):(\d+)$',out,re.M)
    ids=['C'+str(i+1) for i in range(len(controls))]+[str(i) for i in range(len(rows))]
    require(sorted((p,i) for p,i,_ in marks)==sorted((p,i) for i in ids for p in ['begin','end']),'marker mismatch: '+out[:100])
    times={(p,i):int(n) for p,i,n in marks}
    for i,row in enumerate(rows):
        row.update(status='proved',ms=(times['end',str(i)]-times['begin',str(i)])/1e6)
    print(len(rows),'claims;',len(controls),'shared controls; wall s',round(wall,3))
    return rows


def report(rows):
    with duckdb.connect(config={'threads':2}) as db:
        db.register('s',pa.Table.from_pylist(rows))
        print(db.execute('select count(*),count(*) filter(actual!=expected),median(ms),quantile_cont(ms,.95),max(ms) from s').fetchone())
        for col in ['test','family']:
            for row in db.execute(f'''select {col},split,count(*),count(*) filter(expected),count(distinct doc.cc),round(median(ms),3)
                                  from s group by 1,2 order by 1,2''').fetchall():print(*row)


def bench(write=False):
    samples=list(cases(passages()))
    require(len(samples)==len({r['id'] for _,r in samples})==216,'distinct questions')
    for t in TESTS:
        src=[r['question']['doc'] for s,r in samples if s=='held' and r['question']['claim']['test']==t]
        require(len(src)>=10 and len({d['cc'] for d in src})>=5,'coverage '+t)
    rows=run(samples); report(rows)
    if write:
        tmp=ROOT/'proof_study.parquet.new'
        pq.write_table(pa.Table.from_pylist(rows),tmp,compression='zstd')
        require(pq.read_table(tmp).to_pylist()==rows,'roundtrip')
        tmp.replace(ROOT/'proof_study.parquet')
    return rows


if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--write',action='store_true',help='replace release dataset')
    bench(p.parse_args().write)
