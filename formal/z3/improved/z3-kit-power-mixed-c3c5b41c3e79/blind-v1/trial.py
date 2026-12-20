"""blinded interfaces for power regression."""
from pathlib import Path
from hashlib import sha256
import subprocess,ast,sys,json,itertools
assert __debug__
def dump(o):return json.dumps(o,sort_keys=True,separators=(',',':'))+'\n'
def h(x):return sha256(dump(x).encode()).hexdigest()
def run(program,payload,*args):
    return json.loads(subprocess.run([sys.executable,'-B',program,*args],input=dump(payload),
                       text=True,stdout=subprocess.PIPE,check=True,timeout=30).stdout)

def load_reference():
    env=dict(product=itertools.product,combinations=itertools.combinations,D=[0,1])
    wanted={'hits','labels','mutants','pool'}
    funcs=[n for n in ast.parse(Path('../power_contrast1.py').read_bytes()).body
           if isinstance(n,ast.FunctionDef) and n.name in wanted]
    assert len(funcs)==len(wanted)
    exec(compile(ast.Module(funcs,[]),'reference','exec'),env)
    return env

def holdout():
    # Six bits: three possible actors at each tick. Encode one row per active tick,
    # changing order on the other side. Non-empty sides, no training-pool labels.
    def expand(mask):
        return [dict(actor='hold'+str(i%3),when=[i//3]*2) for i in range(6) if mask>>i&1]
    for a,g in itertools.product(range(1,64),repeat=2):
        missing=a & ~g
        yield dict(acts=expand(a),grants=expand(g)[::-1]), [bool(missing&7),bool(missing&56)]

def inputs(ref):
    rules={}; expected={}; coverage={}
    def add(r,w):
        k=h(r); assert rules.setdefault(k,r)==r and expected.setdefault(k,w)==w
        assert list(ref['hits'](r))==w
        return k
    for i,s,c in zip(Path('../ids').read_text().splitlines(),open('../sources.jsonl'),open('../cards.jsonl'),strict=True):
        src,card=map(json.loads,(s,c)); assert i==src['original_id']==card['original_id'] and i not in coverage
        q=src['record']['question']; u=card['controls']; v,=u['supplement']
        coverage[i]=[add(q['rules'],card['slots']),add(q['twin']['rules'],card['twin_slots']),
                     add(u['erased_clean'],u['predicted'][0]),add(u['erased_fault'],u['predicted'][1]),
                     add(v['input'],v['expected'])]
    shared=len(rules)
    pool={add(r,list(ref['hits'](r))) for r in ref['pool']()}
    before=len(rules)
    hold={add(r,w) for r,w in holdout()}
    assert len(coverage)==202 and len(pool)==441 and len(hold)==3969 and len(rules)==before+3969
    summary=dict(receipts=len(coverage),uses=sum(map(len,coverage.values())),receipt_unique=shared,
                 pool=len(pool),pool_new=before-shared,holdout_new=len(hold),unique=len(rules),
                 requests_sha=h(rules),coverage_sha=h(coverage))
    return rules,expected,summary,coverage

def candidates(ref,r,bits):
    x,y=bits
    return dict(clean=bits,flip0=[not x,y],flip1=[x,not y],both=[not x,not y],**ref['mutants'](r))

def save(name,o):
    out=dump(o)
    if sys.argv[1]=='create':
        with open(name,'x') as f:f.write(out)
    else: assert sys.argv[1]=='check' and Path(name).read_bytes()==out.encode(),name

def trial():
    ref=load_reference(); rules,want,summary,coverage=inputs(ref)
    sys.path.insert(0,"../../../../../kit/formal")
    import schema
    for r in rules.values():schema.validate("power",r)
    # Pseudonyms determined before seeing any evaluations. Preserve no input order information.
    salt=sha256(Path('../SHA256SUMS').read_bytes()).hexdigest()
    mapping={h([salt,m])[:16]:m for m in ['interval','nested','inventory']}
    pred={k:run('predict.py',rules,m) for k,m in sorted(mapping.items())}
    matrix={k:[want[k],candidates(ref,r,want[k])] for k,r in rules.items()}
    report=run('judge.py',dict(reference=matrix,predictions=pred))
    summary.update(matrix_sha=h(matrix),output_sha={k:h(p) for k,p in pred.items()},
                   candidates=len(rules)*16)
    score=dict(summary=summary,anonymous=report)
    save('anonymous.json',score)
    save('reveal.json',dict(score_sha=h(score),mapping=mapping))
    save('coverage.json',coverage)
    assert sorted(mapping[k] for k in report['keep'])==['interval','nested']
    for k,v in report['results'].items():
        c=v['counts']; assert sum(c.values())==summary['candidates']
        if mapping[k]=='inventory': assert min(c['FP'],c['FN'])>0
        else:assert not (v['disagree'] or c['FP'] or c['FN'])
        print(mapping[k],v['disagree'],c)
    print({k:v for k,v in summary.items() if type(v)==int})
trial()
