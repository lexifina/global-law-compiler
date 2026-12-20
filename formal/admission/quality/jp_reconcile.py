"""Frozen readers; only convert formats here. See jp-plan.md."""
from pathlib import Path
from collections import Counter
from checks import *
import importlib.util,gzip
ROOT=Path(__file__).resolve().parent

def pinned(file,h):
    b=(ROOT/file).read_bytes();require(sha(b)==h,'pin:'+file);return b

def module(name,file,h):
    import types
    b=pinned(file,h);m=types.ModuleType(name);exec(compile(b,file,'exec'),m.__dict__);return m

A=module('japan','japan.py','86f317eefb606e799c5640ffd2047639842199f73aca8e888edb0601f82ee9d1')
B=module('jaread','../register/jaread.py','6cbdf667d95e007a62ced809fe960ec692337a628229516f2aa43b9444d89fbb')
ROLES='opener eligible quorum decider basis vote equal'.split()
GROUP={'members':'委員','members + relevant temporary members':'委員及び議事に関係のある臨時委員','members + relevant special members':'委員及び議事に関係のある特別委員'}
def adapt(t):
    b=B.read(t).get('read',[])
    if not b:return None
    x={e['role']:e for e in b};require(len(x)==len(b),'B roles')
    require(all(e['printed']==t[e['start']:e['end']]for e in b),'B print')
    val=lambda k:x[k]['value'];out=[]
    def put(role,k,v):
        out.append(dict(role=role,start=x[k]['start'],end=x[k]['end'],value=v))
    def convert(k,subject,base):
        m=re.fullmatch(r'(\d+) \* '+subject+r' (>|>=) (\d+) \* '+base,val(k));require(m,'fraction only')
        return [{'>' : 'gt','>=':'ge'}[m[2]],int(m[3]),int(m[1])]
    require(val('tie')=='favor = against','tie')
    pop=GROUP[val('quorum_population')];require(val('decision_population')=='present '+val('quorum_population'),'population')
    put('opener','quorum_clause',dict(name=val('body'),alias=val('alias'if 'alias'in x else 'body'),decision_requires_opening={'open':False,'open_and_resolve':True}[val('quorum_necessary_for')]))
    put('eligible','quorum_population',pop)
    put('quorum','quorum_limit',convert('quorum_limit','present','entire_group'))
    put('decider','decision_clause',val('decision_body'))
    put('basis','decision_population',['present',pop])
    put('vote','ordinary_decision_limit',convert('ordinary_decision_limit','favor','present'))
    put('equal','tie_clause',val('decider_on_tie'))
    return out

def records():
    f=ROOT/'jp-012578fd86491fc598413a3b694e.gz'
    src=pinned('ja-blind.jsonl','555cc6caea2b0ca7d86719f1e0a3192ba9236d766656f0c3140e02970fe17fa5')
    b=json.loads(pinned('../register/jaread.json','8779b1180abda1baf97f296278ed960049083cfae5791325095523768fda99fd'))['rows']
    with gzip.open(f)as g:
        for i,(v,l,y) in enumerate(zip(g,src.splitlines(),b,strict=True)):
            r=json.loads(v);t=source(r);require(t==json.loads(l) and y==dict(id=sha(t),index=i,**B.read(t)),'frozen read mismatch')
            yield i,r

def align(r):return bind(r,A.read,adapt,ROLES)
if __name__=='__main__':
    c=Counter();ids=[];texts=set()
    for i,r in records():
        t=r['text'];a=A.read(t);b=B.read(t).get('read')
        c[bool(a),bool(b)]+=1
        if a and b:
            got=align(r);texts.add(sha(t));ids.append(i)
            require(all(got[k]['value']==['gt',1,2]for k in ('quorum','vote')),'different shape')
        elif a or b:print('A only'if a else 'B only',i)
    print(c,'aligned',len(ids),'texts',len(texts),'IDs',ids)
