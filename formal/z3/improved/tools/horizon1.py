"""W02 register-screen mutation test, not an authority check.
From a group directory: python -B ../tools/horizon1.py stage|check. No packet access.
"""
import ast,datetime as dt,gzip,hashlib,json,re,sys
from collections import namedtuple
from pathlib import Path
from impossible1 import meet
if not __debug__: raise RuntimeError('requires assertions')
BASE=Path('../../../../waves/w02')
UNIT='civil day ordinal'

def pinned(file,digest):
    body=(BASE/file).read_bytes()
    assert hashlib.sha256(body).hexdigest()==digest,file
    return ast.parse(body).body

def producer():
    # Compile only the pinned parser, screen and construction of q; no I/O or solver code.
    a=pinned('common.py','a041f9235b3a97f078e5dd2ce2abf54407982447aa8aa2dd251f94b2978f045f')
    b=pinned('formal/check.py','da4acf7d0d827c387c60480e12b3b2c4a560c6dd4663a4c874692aff0af1c3e8')
    keep=[n for n in a if isinstance(n,ast.Assign) and n.targets[0].id in ('Record','screen')
          or isinstance(n,ast.FunctionDef) and n.name in ('records','done')]
    f,=[n for n in b if isinstance(n,ast.FunctionDef) and n.name=='blocked']
    i,=[i for i,n in enumerate(f.body) if isinstance(n,ast.Assign) and n.targets[0].id=='q']
    assert ast.unparse(f.body[i+1])=='l = lock(q)'
    f.body=f.body[:i+1]+[ast.Return(ast.Name('q',ast.Load()))]
    env=dict(re=re,dt=dt,namedtuple=namedtuple,__name__='screen_slice')
    exec(compile(ast.fix_missing_locations(ast.Module(keep+[f],[])),'<screen_slice>','exec'),env)
    return env['screen'],env['blocked'],env['records'],env['done']

def ordinal(d):
    # Jan 1 of year 1 is 1. Sum completed common years and leap days separately.
    y=d.year-1
    leap=d.year%4==0 and (d.year%100!=0 or d.year%400==0)
    months=[31,28+leap,31,30,31,30,31,31,30,31,30,31]
    n=365*y+y//4-y//100+y//400+sum(months[:d.month-1])+d.day
    assert dt.date.fromordinal(n)==d and d.toordinal()==n
    return n

def strict(x,y):
    return json.dumps(x,sort_keys=True)==json.dumps(y,sort_keys=True)

def replay(w,last):
    day,build,_,_=w
    n=ordinal(day); u=ordinal(last)
    q=build(None,None,None,u,n,UNIT,None)
    assert strict(q['domain'],[0,max(n,u)+1]) and strict(q['rules']['rows'],[[n,n],[0,u]])
    assert strict(q['twin'],dict(x=n,rules=dict(rows=[[n,n],[0,n if last<day else n-1]])))
    for k,r in enumerate((q,q['twin'])):
        first,second=r['rules']['rows']
        ans=meet(*q['domain'],*first,*second)
        assert ans== (None if (last<day)^bool(k) else (n,n))
    assert strict([(p['x'],p['hit']) for p in q['decided']],[[0,True],[n,last<day]])
    return q

def synthetic(w,dates):
    day,_,parse,screen=w
    tested=0
    invalid=['1900-02-29','2100-02-29','2026-12-32','missing']
    for flag in (True,False):
        for s in sorted({d.isoformat() for d in dates})+invalid:
            text=f'32000R0001\nAdopted: synthetic | In force: {flag} | Ended: {s}'
            r,=parse(text)
            assert r.neg is (not flag)
            if s in invalid:
                assert r.end is None and not screen(r)
            else:
                assert r.end.isoformat()==s
                q=replay(w,r.end)
                assert bool(screen(r))==(not flag and q['decided'][1]['hit'])
            tested+=1
    return tested

def run(rows,mode):
    w=producer(); day=w[0]; earlier=day-dt.timedelta(days=1); later=day+dt.timedelta(days=1)
    n=ordinal(day); out=[]; seen=set()
    late=replay(w,later)
    for r in rows:
        if r['unit']!=UNIT:continue
        u=r['rules']['rows'][1][1]
        assert type(u) is int and 0<u<n
        d=dt.date.fromordinal(u); seen.add(d)
        q=replay(w,d)
        for k in ('domain','rules','twin','claim'):
            assert strict(r[k],q[k if k!='claim' else 'hit'])
        assert strict(r['worked'],[[p['x'],p['hit']] for p in q['decided']])
        # Mutate only the global screen, leave point membership intact.
        ends=[a['rules']['rows'][1][1] for a in (q,q['twin'],late)]
        assert [e<n for e in ends]==[True,False,False]
        assert [e!=n for e in ends]==[True,False,True]
        assert [e<=n for e in ends]==[True,True,False]
        assert r['attack']['global_hit'] is True and r['provenance']['global_twin'] is False
        out.append(dict(id=r['id'],end=str(d),need=str(day),later=str(later),
                        original_and_twin_and_probe=ends,strict_before=[True,False,False],
                        unequal=[True,False,True],inclusive_before=[True,True,False],
                        probe_domain=late['domain'],probe_rows=late['rules']['rows'],
                        replay=f'The supplied end {d} precedes {day}. Equality in the twin clears both tests (< and !=). Extend through {later} instead: {day} still qualifies, but != reports empty.'))
    assert out and len(out)==len({p['id'] for p in out})
    tests=synthetic(w,seen|{earlier,day,later,dt.date(1,1,1),dt.date(2000,2,29),dt.date(2024,2,29),dt.date(9999,12,31)})
    data=''.join(json.dumps(p,sort_keys=True)+'\n' for p in out)
    path=Path('horizon.jsonl')
    if mode=='stage':
        with path.open('x') as f:f.write(data)
    else:assert path.read_bytes()==data.encode()
    print(f'horizon: {len(out)} earlier/equal pairs ({len(seen)} distinct earlier); != survives all, <= none; one later probe kills !=; {tests} synthetic parser checks')

if __name__=='__main__':
    assert sys.argv[1:] in (['stage'],['check'])
    with gzip.open('sources.json.gz') as f:run(json.load(f)['rows'],sys.argv[1])
