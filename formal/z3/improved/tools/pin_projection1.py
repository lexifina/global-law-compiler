"""proofimp-z3-20261217-0920
One projection check for the same operator. From group cwd, use python -B.
"""
import ast,sys,json,hashlib,itertools
from pathlib import Path as P
assert __debug__
sys.path.insert(0,str(P.cwd()))
from credit import direct
sha=lambda b:hashlib.sha256(b).hexdigest()

def sources():
    method=P('../../../register/method.py').read_bytes()
    assert sha(method)=='1d8bfa35870ecb49ef775980d2cc1354c598237e7b2ce3e15b420ff510a7b38b'
    tree=ast.parse(method)
    def rhs(name):
        node,=[n.value for n in ast.walk(tree) if isinstance(n,ast.Assign) and n.lineno>=46 and len(n.targets)==1 and isinstance(n.targets[0],ast.Name) and n.targets[0].id==name]
        return node
    stmt=rhs('f'); arms=stmt.elts[2]
    assert ast.unparse(arms.slice)=='j' and ast.unparse(rhs('ans'))=='str(s.check(*f))'
    assert ast.unparse(rhs('truth').value.elts[0])=='x != y'
    # Slot 0 is the same operation. Rename the two decision symbols to a,b.
    assert [ast.unparse(x) for x in [*stmt.elts[:2],arms.value.elts[0]]]==['a == x','c == y','a == c'] and len(stmt.elts)==3
    assert b"a,c=z.Ints('a b')" in method and b"op=['same'," in method
    assert sha(P('credit.py').read_bytes())=='9a936406af7b91fd3d192665880a416908e70f689caae980a36c3f9befa72b54'
    return direct() # verifies the complete AST for op['same']

header='''(set-logic LIA)
(declare-const x Int)
(declare-const y Int)
(define-fun direct () Bool (distinct x y))
'''
clauses=['(= a x)','(= b y)','(= a b)']
def projected(atoms):
    return '(exists ((a Int) (b Int)) (and '+' '.join(sorted(atoms))+'))'

def plan():
    full=projected(clauses)
    def mismatch(t): return '(xor direct (not '+t+'))'
    tests=[('free background','true','sat'),('clean disagreement',mismatch(full),'unsat')]
    for i,c in enumerate(clauses):
        # Dropping any one conjunct admits a spurious solution on unequal inputs.
        terms=clauses[:i]+clauses[i+1:]
        tests.append(('drop '+c,'(and (= x 0) (= y 1) '+mismatch(projected(terms))+')','sat'))
    tests.append(('lose ties','(and (= x 0) (= y 0) '+mismatch(projected(clauses[:2]+['(distinct a b)']))+')','sat'))
    stream=header; keys={}
    for name,body,want in tests:
        atom='(assert '+body+')\n(check-sat)\n'
        k=sha((header+atom).encode());assert k not in keys
        keys[k]=dict(test=name,expect=want)
        stream+='(push 1)\n'+atom+'(pop 1)\n'
    return stream.encode(),keys

def replay(rows,fn):
    # Separate finite check of the two equality types and concrete fault witnesses.
    for x,y in itertools.product(range(2),repeat=2):
        vals=[[a==x,b==y,a==b] for a,b in itertools.product(range(2),repeat=2)]
        assert fn(x,y)==(not any(map(all,vals)))
        if x!=y:
            for i in range(3):assert any(all(v[:i]+v[i+1:]) for v in vals)
        else:assert not any(l and r and not eq for l,r,eq in vals)
    ids=P('ids').read_text().splitlines(); assert len(set(ids))==len(ids)==126
    counts=[0,0]
    for i,e in zip(ids,rows,strict=True):
        x,y=e['background'];assert e['id']==i and type(x)==type(y)==int and min(x,y)>=0
        assert fn(x,y) is e['flag']; counts[int(fn(x,y))]+=1
    assert counts==[1,125];return counts

def check(folder,keys,b,fn):
    assert (folder/'bridge.smt2').read_bytes()==b
    out=(folder/'bridge.out').read_bytes()
    for entry,obs in zip(keys.values(),out.decode().splitlines(),strict=True):
        assert obs==entry['expect'];entry['observed']=obs
    counts=replay(map(json.loads,P('evidence.jsonl').read_text().splitlines()),fn)
    print(json.dumps(dict(items=sum(counts),sat=counts[0],unsat=counts[1],cache=keys,
       method=sha(P('../../../register/method.py').read_bytes()),stream=sha(b),response=sha(out)),sort_keys=True,indent=2))

if __name__=='__main__':
    fn=sources();b,keys=plan();mode,=sys.argv[1:]
    if mode=='emit':sys.stdout.buffer.write(b)
    else:check(P(mode),keys,b,fn)
