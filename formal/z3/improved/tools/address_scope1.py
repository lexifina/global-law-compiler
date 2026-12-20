"""proofimp-z3-20261217-1455.
Preflight for sharing feature bits across address tables. Conditional on supplied
prefix lengths and pins, not a claim about what any address means in a text.
"""
import sys,json,gzip
from pathlib import Path
from functools import lru_cache
from collections import defaultdict,Counter
from address_joint1 import Batch,count,lit,both,H,wire
assert __debug__
MODES=['sizes','paired','extra_pin','all']
def groups():
    S={r['id']:r['doc'] for r in json.load(gzip.open('sources.json.gz'))['rows'] if r['unit']=='table row'}
    D=defaultdict(list)
    for t in map(json.loads,open('addresses.jsonl')):
        keys={tuple(d[k] for k in ('cc','act_id','lang')) for d in (S.pop(r['id']) for r in t['rows'])}
        key,=keys;D[key].append(t)
    assert not S
    return D

def bits(x):return [i for i in range(x.bit_length()) if x>>i&1]
def solve(T,S,mode):
    # First path: grouped, pinned systems of exact counts. Pick bits in
    # lexical order, caching suffixes by the residual target vector.
    pinned={};eqs=set()
    for i in bits(S):
        t=T[i]; p='extra_pin' if mode=='extra_pin' else 'paired'
        for f,d in t[p]['features'].items():
            U=t['universe'];M=set(d['members']);eqs.add((tuple((f,a) for a in U),len(M)))
            for a in (U if mode=='all' else [] if mode=='sizes' else d['pinned']):
                if pinned.setdefault((f,a),a in M)!=(a in M):return None
    A=sorted(eqs);V=sorted({v for E,k in A for v in E}-pinned.keys())
    @lru_cache(None)
    def rec(j,R):
        if any(r<0 or r>sum(v in E for v in V[j:]) for (E,k),r in zip(A,R)):return None
        if j==len(V):return ()
        for b in (0,1):
            nxt=rec(j+1,tuple(r-b*(V[j] in E) for (E,k),r in zip(A,R)))
            if nxt is not None:return (b,)+nxt
    model=rec(0,tuple(k-sum(pinned.get(v,0) for v in E) for E,k in A));rec.cache_clear()
    if model is None:return None
    Y=sorted([v for v in pinned if pinned[v]]+[v for v,b in zip(V,model) if b]);assert all(len(set(E)&set(Y))==k for E,k in A)
    return Y

def verify(batch,T,key,mode,queries):
    # Second path: take the individual ungrouped order/k rows, not the
    # feature dictionaries or residuals. A single activation per table.
    X=sorted({(r['feature'],a) for t in T for r in t['rows'] for a in r['order']})
    V={x:'p'+str(i+len(T)) for i,x in enumerate(X)};cons=[]
    for i,t in enumerate(T):
        for r in t['rows']:
            A=r['order'];f=r['feature'];k=r['k'];P=[r['original'],r['twin']]
            if mode=='extra_pin':P+=r['worked']
            if mode=='all':P=A
            if mode=='sizes':P=[]
            eq=f'(= {count(V[f,a] for a in sorted(A))} {k})'
            for c in [eq]+[lit(V[f,a],A.index(a)<k) for a in sorted(set(P))]:cons.append(f'(=> p{i} {c})')
    # Unmentioned guards can be false. Background imposes no activations.
    tests=[(bits(s),both(f'p{i}' for i in bits(s)),'sat' if b else 'unsat') for s,b in sorted(queries.items())]
    batch.section([key,mode],len(T)+len(V),cons,tests)

def partitions(S):
    if not S:yield ();return
    # Restricted-growth recursion: add least bit to a block, or create one.
    y=S&-S
    for t in partitions(S-y):
        yield (y,)+t
        for i in range(len(t)):yield t[:i]+(t[i]|y,)+t[i+1:]

def check(T,key,mode,batch):
    n=len(T);assert 2<=n<=9
    U=(1<<n)-1;W={s:solve(T,s,mode) for s in range(U+1)};ok={s for s in W if W[s] is not None}
    assert 0 in ok and all(1<<i in ok for i in range(n))
    lo=[s for s in W if s not in ok and all(s^(1<<i) in ok for i in bits(s))]
    hi=[s for s in W if s in ok and all(s|(1<<i) not in ok for i in bits(U^s))]
    for s in W:
        assert (s in ok)==any(s&t==s for t in hi)==all(s&t!=t for t in lo)
    drops={s^(1<<i) for s in lo for i in bits(s)}
    verify(batch,T,key,mode,{s:s in ok for s in {0,U,*lo,*hi,*drops}})
    count_by_size=Counter();best=None;tested=0
    for t in partitions(U):
        tested+=1
        if all(c in ok for c in t):
            count_by_size[len(t)]+=1
            if best is None or len(t)<len(best):best=t
    # A deletion certificate is a concrete set of true bits, others false.
    examples=sorted(set(best)|set(hi)|drops)
    d=dict(mode=mode,feasible=len(ok),tested=tested,hist=sorted(count_by_size.items()),minimum=len(best),
           cores=list(map(bits,lo)),maximal=list(map(bits,hi)),split=list(map(bits,best)),models=[[bits(s),W[s]] for s in examples])
    print('scope',mode,'tables',n,'feasible',len(ok),'cores',dict(Counter(map(len,d['cores']))),'min',len(best),'plans',d['hist'])
    return ok,d

def main(stage):
    B=Batch();out=[]
    for key,T in sorted(groups().items()):
        if len(T)<2:continue
        prev=None;trials=[]
        for mode in MODES:
            ok,d=check(T,key,mode,B);trials.append(d)
            if prev is not None:assert ok<=prev
            prev=ok
        out.append(dict(key=key,tables=[dict(group=t['group'],ids=sorted(r['id'] for r in t['rows'])) for t in T],trials=trials))
    assert out
    def put(name,data):
        if stage:
            with open(name,'xb') as f:f.write(data)
        else:assert Path(name).read_bytes()==data,name
    stream=B.data.encode();ans=''.join(v['expect']+'\n' for v in B.db.values()).encode()
    put('scope.smt2',stream);put('scope.json',wire(out)+b'\n')
    put('scope.cache',wire(dict(stream=H(stream),predicted=H(ans),queries=list(B.db.items())))+b'\n')
    print('scope stream',H(stream),'queries',len(B.db),'uses',sum(len(v['users']) for v in B.db.values()),Counter(ans.splitlines()))
    if not stage:assert Path('scope.out').read_bytes()==ans
if __name__=='__main__':
    assert sys.argv[1:] in (['stage'],['check']);main(sys.argv[1]=='stage')
