"""Extra quarantine check for trusted kit1 adapters; no proof output or admission.
Use in one thread per process. No untrusted programs or SMT. See GUARD.md.
"""
from pathlib import Path
import operator as op
import json, re
import z3 as z
import cvc5
from checks import require, sha, js, text_edit, source, Hold
import kit, second

TOOLS={'checks.py':'0ac9c3033b5ce60d1c4594e3bf5f4d030f5d2f55852e9662a68677f0beb0ede5',
       'second.py':'79864d3ef469637be336b4b95e0aadea629a217eca89500bf3f74e591e80579b',
       'population.py':'5694b4817bf0a62f09782b21d39b3914d305b6086121615a747f5f301be4cdd6',
       'kit.py':'cf98e1a1561a4fdd39e24f619d5d1b6296b8169a4f9079a3b11b5b63e257ee42'}
VERS={'z3':'4.15.4','cvc5':'1.5.0'}

def tools():
    for f,h in TOOLS.items():
        require(sha(Path(__file__).with_name(f).read_bytes())==h,'stale '+f)
    require(VERS==dict(z3=z.get_version_string(),cvc5=cvc5.__version__),'solver drift')

# Strict typed interpretation, Python big integers. No eval/simplify/solver/substitution.
# Both arms checked, even when disabled, so unsupported operators can't hide below guards.
OPS={z.Z3_OP_SUB:op.sub,z.Z3_OP_EQ:op.eq,z.Z3_OP_DISTINCT:op.ne,
    z.Z3_OP_LE:op.le,z.Z3_OP_GE:op.ge,z.Z3_OP_LT:op.lt,z.Z3_OP_GT:op.gt,
    z.Z3_OP_MUL:op.mul,z.Z3_OP_IDIV:op.floordiv,z.Z3_OP_MOD:op.mod,
    z.Z3_OP_IMPLIES:lambda a,b:(not a) or b}

def interpret(e,env):
    require(z.is_app(e) and (z.is_bool(e) or z.is_int(e)),'outside language')
    if z.is_int_value(e):return e.as_long()
    if z.is_true(e) or z.is_false(e):return z.is_true(e)
    k=e.decl().kind();args=e.children()
    if k==z.Z3_OP_UNINTERPRETED:
        require(z.is_int(e) and not args and str(e) in env and type(env[str(e)]) is int,'symbol')
        return env[str(e)]
    v=[interpret(c,env) for c in args];n=len(args)
    require(n>0,'empty')
    if k==z.Z3_OP_ADD:return sum(v)
    if k==z.Z3_OP_AND:return all(v)
    if k==z.Z3_OP_OR:return any(v)
    if k==z.Z3_OP_NOT and n==1:return not v[0]
    if k==z.Z3_OP_UMINUS and n==1:return -v[0]
    if k==z.Z3_OP_ITE and n==3:return v[1] if v[0] else v[2]
    require(n==2 and k in OPS,'operator/arity')
    if k==z.Z3_OP_MUL:require(any(z.is_int_value(a) for a in args),'nonlinear')
    if k in (z.Z3_OP_IDIV,z.Z3_OP_MOD):require(z.is_int_value(args[1]) and v[1]>0,'denominator')
    return OPS[k](*v)

def validate(p):
    fake={str(x):0 for x in p.symbols}
    for e in (*p.domain.values(),*p.laws.values(),p.target):
        require(type(interpret(e,fake)) is bool,'sort')
    if p.metric is not None:require(type(interpret(p.metric,fake)) is int,'metric sort')
    require((p.strength in ('cycles','consistency'))==z.is_true(p.target),'target')
    # True is the joint-feasibility target ONLY. No preselected branch.

def formula(cs):
    s=z.SolverFor('QF_LIA');s.set(timeout=5000);s.add(*cs)
    return '(set-logic QF_LIA)\n'+s.sexpr()+'(check-sat)\n'

class Replay:
    """From trusted typed profile reconstruct all obligations, including deletion order.
    Check a single trial in isolation. No re-use of a supplied SMT string, status or cache.
    """
    def __init__(self,p,a):
        validate(p);self.p=p;self.a=a;self.todo=a['runs'].copy();self.memo={}
        self.atoms=self.sat=0
    def ask(self,k,cs):
        require(k in self.todo,'missing '+k)
        e=self.todo.pop(k);s=formula(cs);h=sha(s)
        require(e['sha256']==h and e['smt']==s,'formula '+k)
        if s not in self.memo:self.memo[s]=second.again(s)
        status=self.memo[s];require(status==e['status'],'status '+k)
        yes=status=='sat';extra={'model'} if yes else set()
        require(set(e)=={'sha256','smt','status'}|extra,'run keys')
        if yes:
            m=e['model'];self.sat+=1;self.atoms+=len(cs)
            require(type(m)==dict and set(m)=={str(x) for x in self.p.symbols}
                    and all(type(x)==int for x in m.values()),'assignment shape')
            require(all(interpret(c,m) is True for c in cs),'model '+k)
        return yes
    def check(self):
        p=self.p;a=self.a;ask=self.ask
        laws=p.laws;domain=p.domain;base=list(domain.values());joint=base+list(laws.values())
        feas=p.strength in ('consistency','cycles');adv=p.target
        require(ask('background',base),'no witness')
        free=ask('opposite_free',base+[z.Not(adv)])
        require(free!=feas and ask('adverse_free',base+[adv]),'vacuity')
        both=ask('joint',joint);require(both or feas,'impossible')
        sat=ask('adverse',joint+[adv]);require(not feas or sat==both,'joint feasibility')
        for k,e in laws.items():
            require(ask('live_'+k,base+[e]) and ask('off_'+k,base+[z.Not(e)]),'dead law')
        optimum=p.metric is not None;value=a['bound'];goal=adv
        if optimum:
            require(sat and type(value) is int,'unsolved optimum')
            require(ask('attain',joint+[adv,p.metric==z.IntVal(value)]),'attainment')
            goal=z.And(adv,p.metric<value)
            require(not ask('better',joint+[goal]),'better')
        else:require(value is None,'no objective')
        reduced=not sat or optimum;full=domain|laws;drops={}
        for k in full:
            opens=ask('omit_'+k,[e for j,e in full.items() if j!=k]+[goal])
            require(reduced or opens,'nonmonotone')
            drops[k]=reduced and opens
        core=None
        if reduced:
            core=list(laws);counter={}
            for k in laws:
                e=a['runs']['shrink_'+k]
                if ask('shrink_'+k,base+[laws[j] for j in core if j!=k]+[goal]):counter[k]=e['model']
                else:core.remove(k)
            require(core,'empty core')
            # The model after an essential drop must still work at final shrink and falsify it.
            for k in core:
                env=counter[k]
                require(all(interpret(laws[j],env) is (j!=k) for j in core),'minimality')
        require(not self.todo,'unrequested queries')
        expected=dict(strength=p.strength,bound=value,adverse=sat,joint=both,
                      opposite_free=free,core=core,deletion=drops,runs=a['runs'])
        require(js(a)==js(expected),'false summary')
        return dict(queries=len(a['runs']),distinct=len(self.memo),sat=self.sat,atoms=self.atoms)

# Frozen files named by trusted hashes. These are PRE-solve constraints on the two
# reading channels, not signatures or proof of their independence.
def pairs(items):
    d=dict(items);require(len(d)==len(items),'duplicate key');return d

def frozen(root,h):
    require(type(h)==str and re.fullmatch(r'[0-9a-f]{64}',h),'pin')
    f=root/h;require(not f.is_symlink() and f.is_file(),'not regular')
    b=f.read_bytes();require(b and sha(b)==h,'changed')
    return b

def document(root,h):
    b=frozen(root,h);d=json.loads(b,object_pairs_hook=pairs)
    require(js(d).encode()==b,'noncanonical')
    return d

def identities(root,a,b):
    require(len({a['channel'],b['channel']})==2 and a['code']!=b['code'],'channel overlap')
    for x in (a,b):
        require(set(x)=={'code','channel','source','strength','extracts'},'precommit keys')
        require(type(x['channel'])==str and re.fullmatch('[a-z][a-z0-9_-]{2,63}',x['channel']),'channel')
        frozen(root,x['code'])

# Gate-side code must pin these artifacts on its own trusted manifest, reload the
# authorised source, vet reader independence, toolchain and framing, and run both
# readers separately before it provides pins. No auto-enrollment from a submission.
def alter(r,bad,stable):
    t=source(r);docs=[r]
    for edit in bad,stable:
        require(type(edit)==list and len(edit)==4 and type(edit[-1]) is str,'text edit')
        u=text_edit(t,*edit);docs.append(dict(r,text=u,source=dict(r['source'],sha256=sha(u))))
    require(len({d['text'] for d in docs})==3,'duplicate edit')
    return docs

def channel(r,plan,name,reader,code):
    """Run per channel in separate approved jobs; result canonical js(...).encode()."""
    docs=alter(r,plan['bad'],plan['stable'])
    return dict(channel=name,source=sha(js(r)),strength=plan['strength'],code=sha(code),
                extracts={sha(d['text']):reader(d['text']) for d in docs})

def replay_candidate(root,pin,authorised):
    """Returns a private investigation bundle ONLY. Errors/unknowns are holds.
    Root, pin and the entire current authorised source are independent verifier inputs.
    """
    tools();root=Path(root);plan=document(root,pin)
    require(set(plan)=={'format','source','strength','bad','stable','prediction','readings'},'plan')
    h=sha(js(authorised));require(plan['source']==h and plan['format']=='kit1.dry1','scope')
    require(authorised['fields']==[],'fields')
    st=plan['strength'];require(st in kit.PROFILES,'strength')
    docs=alter(authorised,plan['bad'],plan['stable']);pred=plan['prediction']
    require(type(pred)==list and len(pred)==2 and js(pred[0])!=js(pred[1]),'predictions')
    require(type(plan['readings'])==list and len(plan['readings'])==2,'readings')
    a,b=(document(root,x) for x in plan['readings']);identities(root,a,b)
    for reading in a,b:
        require((reading['source'],reading['strength'])==(h,st),'wrong frame')
        require(type(reading['extracts'])==dict and set(reading['extracts'])=={sha(x['text']) for x in docs},'coverage')
    def recovered(rd):return lambda t:rd['extracts'][sha(t)]
    tasks=[]
    for d in docs:
        f,p=kit.rebuild(d,st,recovered(a),recovered(b));validate(p);tasks.append((f,p))
    out=[]
    for i,(f,p) in enumerate(tasks):
        result=kit.run(p);counts=Replay(p,result).check()
        require(js(kit.signature(result))==js(pred[i==1]),'unpredicted')
        out.append(dict(role=['base','plant','stable'][i],fields=f,review=result,
                        versions=VERS.copy(),independent_arithmetic=counts))
    return dict(pin=pin,input=authorised,edits=[plan['bad'],plan['stable']],prediction=pred,
                trials=out,disposition='quarantine-not-admitted')
