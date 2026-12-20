"""One-process comparison, private schedules only. Usage: search.py train flat100."""
import time, resource, os, math, sys, gc
clock=time.process_time
begin=clock()
import z3 as z
import eval as concrete
import source as src
from source import json, ROOT
loaded=clock()-begin

def symbolic(q,mode,ms):
    # A new context per question. Joined cases reuse the context only.
    start=clock()
    concrete.audit(q);s=q['starts'];r=q['chain'];m=q['classes'];goal=q['objective']
    calls=[]; checkcpu=0
    ctx=z.Context(); x,y=z.Ints('x y',ctx=ctx)
    def solve(lo,hi,p=None,p2=None): # both bounds inclusive
        nonlocal checkcpu
        t0=clock(); solver=z.Solver(ctx=ctx);solver.add(x>=lo,x<=hi,y>=0,y<=m)
        def v(where,which,prefix):
            u=where
            for j in range(len(r[0])):
                def rate(i):
                    a,b,c,d,e,f=r[i][j]
                    return (u*(a+(b*(where-s[i])+c*y)/d))/e+f
                if which!=None:expr=rate(which)
                else:
                    expr=rate(len(r)-1)
                    for i in reversed(range(len(r)-1)):expr=z.If(where<s[i+1],rate(i),expr)
                if mode=='share':
                    u=z.Int(prefix+str(j),ctx=ctx);solver.add(u==expr)
                else:u=expr
            return u
        if goal=='drop':solver.add(v(x,p,'a')>v(x+1,p2,'b'))
        else:solver.add(v(x,p,'a')==q['t'])
        lim=ms if mode!='split' else math.ceil(ms-(clock()-start)*1000)
        if lim<1:return None,None,'cap'
        solver.set(timeout=lim,threads=1,random_seed=7)
        t=clock();answer=solver.check();delta=clock()-t;checkcpu+=delta
        cause=solver.reason_unknown() if answer==z.unknown else ''
        calls.append([lo,hi,lim,round(t-t0,7),round(delta,7),str(answer),cause])
        if answer==z.unknown:return None,None,cause
        if answer==z.sat:
            witness=[solver.model().eval(k,model_completion=True).as_long() for k in [x,y]]
            return True,witness,''
        return False,None,''
    def work():
        if goal=='target':
            i=q['block'];return solve(s[i],s[i+1]-1,i if mode=='split' else None)
        if mode!='split':return solve(0,s[-1]-2)
        skipped=''
        # First compare the seams; an interior negative projection must not hide a seam.
        for seam in (True,False):
            for i,(a,b) in enumerate(zip(s,s[1:])):
                if seam and i+1==len(r):continue
                if not seam and b==a+1:continue
                ans,packet,cause=solve(b-1,b-1,i,i+1) if seam else solve(a,b-2,i,i)
                if ans or cause=='cap':return ans,packet,cause
                if ans==None:skipped=cause or 'unknown'
        return (None,None,skipped) if skipped else (False,None,'')
    assert len(set(map(len,r)))==1
    ans,packet,cause=work()
    # Ensure cleanup of captured locals within the charged interval.
    del solve,work,ctx
    return ans,packet,dict(calls=calls,why=cause,checkcpu=checkcpu)

settings={'flat100':('flat',100),'flat250':('flat',250),'share100':('share',100),'split100':('split',100)}

def one(q,mode):
    t0=clock();stats={}
    if mode in settings:ans,packet,stats=symbolic(q,*settings[mode])
    elif mode=='sweep':ans,packet=concrete.sweep(q)
    elif mode in ['cut','probe']:ans,packet=concrete.plan(q,mode=='probe')
    else:raise KeyError(mode)
    t1=clock()
    if ans!=None:
        if packet==None:
            assert ans==False
            if 't' not in q:packet=[]
            else:
                alt,packet=concrete.plan(q)
                assert alt==ans
        assert concrete.verify(q,ans,packet)
    t2=clock()
    return dict(answer=ans,packet=packet,search=t1-t0,replay=t2-t1,
                peak=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,**stats)

def panel(name,mode):
    started=clock(); raw=lambda ext:json.loads((ROOT/(name+'.'+ext)).read_text())
    questions=raw('questions');truth=raw('keys');anchors=raw('controls')
    budget=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    out=ROOT/(name+'-'+mode+'.jsonl'); failed=0; total=0; audit=0; answered=0
    with out.open('x') as log:
        for i,t in enumerate(questions):
            if i%8==0:
                while os.getloadavg()[0]>=88:time.sleep(10)
            q=t['q'];k=src.sha(q);assert t['id']==k
            d=one(q,mode);d.update(id=k)
            total+=d['search'];audit+=d['replay']
            print(src.canonical(d),file=log,flush=True)
            if d['answer']!=None:
                answered+=1;assert d['answer']==truth[k][0],(d,k)
            if mode=='cut':
                if truth[k][0]:assert concrete.verify(q,*truth[k])
                for x,y,amounts in anchors[k]:
                    assert concrete.trace(q,x,y)==amounts
                    p=max(j for j,v in enumerate(q['starts']) if x>=v)
                    assert concrete.scalar(q['chain'][p],q['starts'][p],x,y)==amounts[-1]
    print(name,mode,'n',len(questions),'checked',answered,'search',total,'replay',audit,
          'other',clock()-started-total-audit,'import',loaded,'rss0',budget,'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)

if __name__=='__main__':
    resource.setrlimit(resource.RLIMIT_AS,(2**31,2**31))
    resource.setrlimit(resource.RLIMIT_CPU,(480,490))
    print(sys.version,z.get_version_string(),file=sys.stderr)
    panel(*sys.argv[1:])
