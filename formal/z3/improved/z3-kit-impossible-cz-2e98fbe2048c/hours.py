"""Via RO clock replay. Synthetic controls, not legal readings."""
import json,gzip,itertools,re,sys,math
from fractions import Fraction as F
from pathlib import Path
import pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
sys.path.insert(0,'../tools')
from clockgap1 import H,stream,first,Z3
assert __debug__
def emit(**kw):print(json.dumps(kw,sort_keys=True,default=str))
def observed():
    smt,seen,order=stream();pred=Path('clock.pred').read_bytes();out=Path('clock.out').read_bytes()
    assert H(smt)=='34925e82764cdedc08f7493bcfb1c7f62edfec9724e1a4c3690f468acb1f230a' and smt==Path('clock.smt2').read_bytes()
    assert H(pred)=='fd551e35f9b62297fc954e8b00c0083bb43db2a51c3d950fdff389b8188a940b'
    assert H(out)=='925db63396d5318062821fc044729656f7734ea61a26a39fef3288fb6e379525'
    assert json.loads(pred)==dict(z3=Z3,stream=H(smt),tests=[[n,k,seen[k][0]] for n,k in order])
    lines=iter(out.decode().splitlines());assert len(order)==len(seen)==13
    for name,key in order:
        status=next(lines);assert status==seen[key][0]
        m={};words=None
        if status=='sat':
            for pos,var in enumerate('abuvtijx'):
                line=next(lines).strip()
                if pos==0:assert line.startswith('((');line=line[1:]
                if pos==7:assert line.endswith('))');line=line[:-1]
                number=r'([0-9]+(?:\.[0-9]+)?)'
                match=re.fullmatch(r'\('+var+r' (?:'+number+r'|\(/ '+number+' '+number+r'\))\)',line)
                s,n,d=match.groups();m[var]=F(s) if s else F(n)/F(d)
            words=replay(name,**m)
        else:assert status=='unsat'
        emit(test=name,key=key,status=status,model=m,explanation=words)
    assert next(lines,None) is None

def event(z,a,b,u,v):return z>=u and z>=v and z-u<=a and z-v>b

def replay(name,a,b,u,v,t,i,j,x):
    assert min(a,b,u,v)>=0 and i==math.floor(u+a) and j==math.floor(v+b) and x==i
    ok=lambda z:event(z,a,b,u,v)
    clock=[k for k in range(1+int(u+a)) if ok(k)]
    assert first(a,b,u,v)==next(iter(clock),None)
    if name=='background':
        assert i==j==0
        return 'Zero starts and zero caps satisfy the clock constraints; no elapsed excess is required.'
    if name=='rounded_without_start':
        assert i==1 and j==0 and a==0 and x<u and not clock
        return f'Tick {x} beats the second limit but precedes start {u}; comparing just the floors invents an event.'
    if name=='equal_but_shifted':
        assert a==b>=1 and v<1 and u<1 and i==j==1 and ok(t) and not clock
        return f'At {t}, elapsed {t-u} is allowed but {t-v} exceeds {b}. Tick 1 is too early; tick 2 is too late.'
    assert name=='reversed_origin' and a<b and ok(x) and i==2 and j==1
    return f'Despite the smaller first cap, at tick {x} elapsed {x-u} meets {a} and {x-v} exceeds {b}.'

def grid():
    n=0
    for args in itertools.product([F(k,4) for k in range(9)],repeat=4):
        assert first(*args)==next((z for z in range(5) if event(z,*args)),None)
        n+=1
    emit(grid=n,step='1/4',range=[0,2],checked_ticks=[0,4])

def instances():
    rows={r['id']:r for r in json.load(gzip.open('sources.json.gz'))['rows'] if r['unit']=='hour'}
    assert len(rows)==3 and len({(r['doc']['sha'],r['second']['sha']) for r in rows.values()})==1
    # Deliberately producer-label expectations, not a second reader.
    clean=(48,48);short=(48,47)
    expected={'both caps 48':clean,'plant: A extended by one':(49,48),'plant: B shortened by one':short}
    table=pq.read_table('../../../register/audit.parquet',filters=[('id','in',list(rows))],columns=['id','evidence'],use_threads=False)
    for x in sorted(table.to_pylist(),key=lambda d:d['id']):
        r=rows.pop(x['id']);q=json.loads(x['evidence'])['record']['question']
        stem,label=q['scope'].split('Only outer hour caps inclusive, same origin, all other duties apart; facts number positions (414, 207); ')
        ab=expected.pop(label);assert q['domain']==r['domain']==[0,50]
        assert q['rules']==r['rules'] and q['twin']==r['twin']
        witnesses=[]
        for (a,b),rules in [(ab,q['rules']),(short if ab==clean else clean,q['twin']['rules'])]:
            assert rules['rows']==[[0,a],[b+1,50]]
            hits=[z for z in range(51) if event(z,a,b,0,0)]
            assert hits==([] if a<=b else [a]) and first(a,b,0,0)==next(iter(hits),None)
            witnesses.append(hits)
        assert all(d['hit']==(d['x'] not in witnesses[0]) for d in q['decided'])
        assert bool(witnesses[0])!=bool(witnesses[1])
        if ab==clean:
            assert event(F(97,2),48,48,F(1,2),0) and first(48,48,F(1,2),0) is None and first(48,48,1,0)==49
        emit(id=x['id'],control=label,original=witnesses[0],twin=witnesses[1],reading='producer labels only')
    assert not expected and not rows

observed();grid();instances()
