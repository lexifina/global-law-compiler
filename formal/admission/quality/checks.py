"""Review-kit primitives, no admission. Compare closed, independently loaded Strong/1 readings.
Transport contains bytes/anchors and questions, never trusted evidence. Caller is gate code.
"""
from dataclasses import dataclass
from hashlib import sha256
import json,re,itertools
from typing import Callable
import z3 as z
import q

class Hold(ValueError):pass

def require(cond,reason):
    if not cond:raise Hold(reason)

def js(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False)
def sha(x):return sha256(x if type(x)==bytes else x.encode()).hexdigest()

def source(r):
    # Held source re-fetch is external to this helper. Do not trust r or its hash from a card!
    require(set(r)=={'version','text','source','fields'} and r['version']=='strong/1','form')
    s=r['source'];t=r['text'];require(type(t)==str and t and s.get('sha256')==sha(t),'source sha')
    for k in ('cc','collection','act','provision','url','lang'):
        require(type(s.get(k))==str and s[k].strip(),'source '+k)
    require(s['url'].startswith(('https://','http://')),'source url')
    return t

def anchor(t,field):
    require(set(field)=={'role','start','end','value'},'shape')
    i,j=field['start'],field['end']
    require(type(i)==int and type(j)==int and 0<=i<j<=len(t),'span')
    a,b=len(t[:i].encode()),len(t[:j].encode());quote=t.encode()[a:b]
    require(quote.strip() and quote.decode()==t[i:j],'slice')
    return dict(**field,byte_start=a,byte_end=b,slice_sha=sha(quote),quote=quote.decode(),sha256=sha(t))

def fields(t,read):
    # Adapters to a common claim IR are part of trusted reader, not card content.
    raw=read(t);require(type(raw)==list and raw,'reader abstained')
    out=[anchor(t,f)for f in raw];d={x['role']:x for x in out}
    require(len(out)==len(d),'duplicate role')
    return d

def bind(r,reader_a,reader_b,roles):
    # A different function object is necessary, NOT sufficient; provenance still for audit.
    require(reader_a is not reader_b,'same reader');t=source(r)
    a,b=fields(t,reader_a),fields(t,reader_b)
    require(set(a)==set(b)==set(roles) and js(a)==js(b),'reading disagreement')
    return a

def text_edit(t,i,j,old,new):
    require(type(i)==int and type(j)==int and 0<=i<=j<=len(t)and t[i:j]==old and new!=old,'edit')
    return t[:i]+new+t[j:]

def unique(name):return type(name)==str and re.fullmatch('[a-z][a-z0-9_]{0,39}',name)

@dataclass(frozen=True)
class Question:
    strength:str
    symbols:tuple  # free Ints existential in the refutation; no hidden globals
    domain:dict  # sorts/structural background (never the disputed facts)
    laws:dict   # distinct source-level constraints
    target:object  # adverse predicate, not inserted into domain; True only for joint feasibility
    metric:object=None  # minimize integer; use negative for maxima

    def __post_init__(self):
        require(self.strength in q.STRENGTHS,'strength')
        require((self.strength=='optimisation')==(self.metric is not None),'objective')
        if self.metric is not None:require(z.is_int(self.metric),'integer metric')
        vs=[str(x)for x in self.symbols];keys=list(self.domain)+list(self.laws)
        require(len(vs)==len(set(vs))>=2 and all(unique(v) and z.is_const(x) and z.is_int(x) and not z.is_int_value(x)for v,x in zip(vs,self.symbols)),'variables')
        require(self.domain and self.laws and len(keys)==len(set(keys)) and all(map(unique,keys)),'names')
        exprs=[*self.domain.values(),*self.laws.values(),self.target]
        require(all(map(z.is_bool,exprs)),'formula')
        if self.metric is not None:exprs.append(self.metric)
        require(all(z.z3util.get_vars(e)for e in self.laws.values()),'ground law')
        if self.strength not in ('consistency','cycles'):require(z.z3util.get_vars(self.target),'ground goal')
        require(set(self.symbols)==set(x for e in exprs for x in z.z3util.get_vars(e)),'unbound or unused')

class Review:
    def __init__(self,p):self.p=p;self.runs={}
    def test(self,label,cs):
        # Closed profiles only. QF_LIA includes Euclidean div/mod by *positive literals*.
        require(label not in self.runs,'test id')
        s=z.SolverFor('QF_LIA');s.set(timeout=5000);s.add(*cs)
        data='(set-logic QF_LIA)\n'+s.sexpr()+'(check-sat)\n'
        status=s.check();require(status in (z.sat,z.unsat),'solver unknown')
        e=dict(smt=data,sha256=sha(data),status=str(status));self.runs[label]=e
        if status==z.sat:
            m=s.model();vals=[(v,m.eval(v,model_completion=True))for v in self.p.symbols]
            require(all(z.is_true(z.simplify(z.substitute(c,*vals)))for c in cs),'bad model')
            e['model']={str(v):w.as_long()for v,w in vals}
        return status==z.sat

    def optimum(self,cs):
        p=self.p;o=z.Optimize();o.set(timeout=5000);o.add(*cs)
        handle=o.minimize(p.metric);require(o.check()==z.sat,'no optimum')
        x=o.lower(handle);require(z.is_int_value(x),'no attained bound')
        require(self.test('attain',cs+[p.metric==x]),'unattained')
        return x.as_long()

    def run(self):
        p=self.p;base=list(p.domain.values());laws=p.laws
        require(self.test('background',base),'empty background')
        independent=self.test('opposite_free',base+[z.Not(p.target)])
        free=self.test('adverse_free',base+[p.target]);require(free,'impossible adverse case')
        actual=base+list(laws.values());joint=self.test('joint',actual)
        require(joint or p.strength in ('consistency','cycles'),'inconsistent facts')
        feasible=self.test('adverse',actual+[p.target]);bound=None;cut=p.target
        if p.metric is not None:
            bound=self.optimum(actual+[p.target]);cut=z.And(p.target,p.metric<bound)
            require(not self.test('better',actual+[cut]),'strictly better')
        # Deleting a conjunct cannot turn SAT to UNSAT. No twins credit in that case.
        necessity={};core=None;unsat=not feasible or bound is not None
        allc={**p.domain,**p.laws}
        for k in allc:
            changed=self.test('omit_'+k,[v for j,v in allc.items()if j!=k]+[cut]);necessity[k]=unsat and changed
        if unsat:
            core=list(laws)
            for k in list(core):
                if not self.test('shrink_'+k,base+[laws[j]for j in core if j!=k]+[cut]):core.remove(k)
            require(core,'no law in core')
        return dict(strength=p.strength,bound=bound,adverse=feasible,joint=joint,
                    opposite_free=independent,core=core,deletion=necessity,runs=self.runs)
