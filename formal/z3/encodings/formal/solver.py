"""Z3 compilation (independent from replay). Every predicate checked extensionally."""
import sys,time
from .schema import ROOT,verify,check,require
from .replay import replay,point,readback

if (ROOT/'.deps').is_dir(): sys.path.insert(0,str(ROOT/'.deps'))
import z3 as z


def compile_rules(t,r,x):
    def has(i): return z.And(x>=i[0],x<=i[1])
    def union(rows): return z.Or(*map(has,rows))
    p={}
    if t in ('bands','impossible'):
        rows=[has(a) for a in r['rows']]
        p.update({f'branch:{i}':row for i,row in enumerate(rows)})
        n=z.Sum([z.If(a,1,0) for a in rows])
        if t=='bands': p.update(gap=n==0,overlap=n>=2,hit=n!=1)
        else: p.update(eligible=z.And(rows),hit=n<len(rows))
    elif t in ('limits','countries','clocks'):
        def time_ok(c):
            elapsed=x-c['start']-c['excluded_hours']
            if c['period']=='hour': ok=elapsed<=c['amount']
            else:
                ordinal=(x-c['excluded_hours'])/24 - c['start']//24
                ok=ordinal+int(c['include_first'])<=c['amount']
            return z.And(x>=c['start'],ok)
        build=time_ok if t=='clocks' else union
        a,b=build(r['a']),build(r['b'])
        p['branch:a']=a; p['branch:b']=b
        if t!='clocks':
            for side in ('a','b'):
                for j,cell in enumerate(r[side]): p[f'branch:{side}:{j}']=has(cell)
        p.update(a_only=z.And(a,z.Not(b)),b_only=z.And(b,z.Not(a)),
                 both=z.And(a,b),neither=z.Not(z.Or(a,b)))
        p['hit']={**p,'same':a==b,'either':z.Xor(a,b)}[r.get('mode','either')]
    elif t=='outcomes':
        rows=r['rows']
        guards=[has(o['when']) for o in rows]; win=[]
        for i,row in enumerate(rows):
            p[f'branch:{i}']=guards[i]
            blocks=[]
            for j,other in enumerate(rows):
                for a,b in zip(row['rank'],other['rank']):
                    if a==b: continue
                    if b>a: blocks.append(guards[j])
                    break
            w=z.And(guards[i],z.Not(z.Or(*blocks)))
            p[f'win:{i}']=w; win.append(w)
        p['silent']=z.Not(z.Or(guards))
        p['hit']=z.Or(*[z.And(w,win[j]) for i,w in enumerate(win) for j in range(i)
                        if rows[i]['answer']!=rows[j]['answer']])
    elif t=='power':
        bad=[]; active=[]
        for k in r:
            for i,row in enumerate(r[k]): p[f'branch:{k}:{i}']=has(row['when'])
        for a in r['acts']:
            active.append(has(a['when']))
            authorized=union([g['when'] for g in r['grants'] if g['actor']==a['actor']])
            bad.append(z.And(active[-1],z.Not(authorized)))
        p.update(silent=z.Not(z.Or(active)),hit=z.Or(bad))
    elif t=='circle':
        f,g=z.BoolVal(False),z.BoolVal(True)
        for i,step in enumerate(r['steps']):
            pos,neg=union(step['yes']),union(step['no'])
            for k in ('yes','no'):
                for j,cell in enumerate(step[k]): p[f'branch:{i}:{k}:{j}']=has(cell)
            p[f'fallback:{i}']=z.Not(z.Or(pos,neg))
            def advance(v):
                return z.If(pos,True,z.If(neg,False,v if step['otherwise']=='copy' else z.Not(v)))
            f,g=advance(f),advance(g)
        p.update(none=z.And(f,z.Not(g)),multiple=z.And(z.Not(f),g),hit=z.Xor(f,g),unique=f==g)
    else:
        # At most |nodes| transitions before a terminal or a repeated node.
        names=['live','dead','unknown',*r['nodes']]
        n=z.IntVal(-1)
        for i,row in enumerate(r['entries']):
            e=has(row['when']); p[f'branch:{i}']=e
            n=z.If(e,names.index(row['to']),n)
        edges=z.K(z.IntSort(),-1)
        for i,name in enumerate(names):
            edges=z.Store(edges,i,names.index(r['nodes'].get(name,name)))
        visited=[]
        for _ in r['nodes']:
            visited.append(n); n=z.Select(edges,n)
        for i,name in enumerate(names[3:],3):
            p['branch:node:'+name]=z.Or(*[v==i for v in visited])
        p.update(live=n==0,dead=n==1,unknown=n==2,cycle=n>=3,hit=z.Or(n==1,n>=3))
    return p


class Stop(Exception): pass


def solve(record,timeout_ms=2000,pin=None):
    start=time.perf_counter()
    require(z.get_version_string()=='4.15.4','wrong Z3 version')
    require(type(timeout_ms) is int and 0<timeout_ms<=60000,'timeout_ms 1..60000 per call')
    q=verify(record,'z3',pin); check(q)
    t=q['template']; domain=q['domain']; l,h=domain
    x=z.Int('case'); sv=z.Solver(); sv.set(timeout=timeout_ms)
    sv.add(x>=l,x<=h)
    out=dict(id=record['id'],receipt=record['receipt'],doc=q['doc'],second=q['second'],
             z3=z.get_version_string(),queries=0,review=[],status='unknown',timeout_ms=timeout_ms)
    def ask(expr,label):
        out['queries']+=1
        result=sv.check(expr)
        if result==z.unknown:
            out['reason']=label+': '+sv.reason_unknown(); raise Stop
        if result==z.unsat: return None
        return sv.model().eval(x,model_completion=True).as_long()
    def agree(ok,label,at=None):
        if not ok:
            out.update(status='disagreement',reason=label,at=at,regression=record); raise Stop
    def run(r,side):
        tests=compile_rules(t,r,x); rg,grid=replay(t,r,domain)
        agree(set(tests)==set(rg),'predicate names')
        details=out[side]=dict(ranges=rg,boundaries=grid,witness={})
        diffs=[]
        for k,p in tests.items():
            expected=z.Or(*[z.And(x>=u,x<=v) for u,v in rg[k]])
            diffs.append(z.Xor(p,expected))
            w=ask(p,side+' '+k); details['witness'][k]=w
            agree((w is not None)==bool(rg[k]) and (w is None or point(t,r,w)[k]),side+' '+k,w)
            if k.startswith('branch:') and w is None: out['review'].append(side+' unreachable '+k)
        # Covers all inputs including each endpoint ±1; no sampled equivalence.
        bad=ask(z.Or(diffs),side+' set comparison')
        agree(bad is None,side+' replay sets',bad)
        details['inactive_derived']=[k for k in rg if k.startswith(('win:','fallback:')) and not rg[k]]
        if rg.get('unknown'): out['review'].append(side+' incomplete target')
        if t=='clocks' and any(l<c['start'] for c in r.values()): out['review'].append(side+' includes pre-start cases')
        details['global_hit']=not rg['eligible'] if t=='impossible' else bool(rg['hit'])
        if rg.get('unknown'): details['global_hit']=None
        details['reachability']='check explicit branch:* witnesses; inactive_derived lists shadowed winners or unused fallbacks'
        return rg
    try:
        out['possible']=ask(x>=l,'domain')
        agree(out['possible'] is not None,'no possible input')
        rg=run(q['rules'],'original'); out['readback']=readback(q,rg)
        for test in q['decided']:
            if point(t,q['rules'],test['x'])['hit']!=test['hit']:
                out['review'].append('wrong decided answer at '+str(test['x']))
        w=q['twin']; run(w['rules'],'twin')
        changed=point(t,q['rules'],w['x'])['hit']!=point(t,w['rules'],w['x'])['hit']
        out['twin_caught']=changed
        if not changed: out['review'].append('missed twin')
        if not out['review']:
            out['status']='hit' if out['original']['global_hit'] else 'clear'
        elif not any('incomplete' in k for k in out['review']): out['status']='review'
    except Stop: pass
    if out['status'] not in ('clear','hit'):
        out['usable']=False
    else: out['usable']=True
    out['ms']=round((time.perf_counter()-start)*1000,3)
    return out
