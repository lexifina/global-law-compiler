"""Identity-sensitive graph diagnostic.
Tokens s,t and edge endpoints are arbitrary Ints, not consecutive indices.
Compute walks ending at each edge, up to n edges. Empty walk only for reach.
"""
from itertools import product
from functools import lru_cache
import sys
class Values:
    eq=staticmethod(lambda x,y:x==y)
    both=staticmethod(lambda *x:all(x))
    either=staticmethod(lambda *x:any(x))
    save=staticmethod(lambda x:x)
    def height(self,v):return sum(v)

class Terms:
    def __init__(self,reverse):self.lines=[];self.rev=reverse
    def emit(self,s):self.lines.append(s)
    def seq(self,v):return v[::-1] if self.rev else v
    def op(self,k,v):return '('+k+' '+' '.join(self.seq(v))+')'
    def eq(self,x,y):return self.op('=',[x,y])
    def both(self,*xs):return self.op('and',xs)
    def either(self,*xs):return self.op('or',xs)
    def height(self,v):return self.op('+',[f'(ite {b} 1 0)' for b in v])
    def decl(self,n,t):
        self.emit(f'(declare-const {n} {t})');return n
    def save(self,x):
        n=self.decl(('tmp' if self.rev else 'b')+str(len(self.lines)),'Bool')
        self.emit(f'(assert (= {n} {x}))');return n

def walks(f,ids,on):
    s,t,*z=ids;n=len(on);assert len(z)==2*n and n
    tail=z[::2];head=z[1::2];allof,one,save=f.both,f.either,f.save
    start=[save(f.eq(s,x)) for x in tail]
    link=[[save(f.eq(u,v)) for u in tail] for v in head]
    # Each column j: active edge j at end of a walk of EXACTLY k edges.
    # For a cycle test, any starting node is allowed.
    def extend(old):
        return [save(allof(on[j],one(*(allof(old[i],link[i][j]) for i in range(n))))) for j in range(n)]
    anywalk=[on];rooted=[[save(allof(b,a)) for b,a in zip(on,start)]]
    for k in range(1,n):anywalk.append(extend(anywalk[-1]));rooted.append(extend(rooted[-1]))
    # No acyclic graph has a walk of n+1 edges. Height is number of nonempty
    # suffix lengths present (1 through longest length in the acyclic case).
    cycle=save(one(*extend(anywalk[-1])))
    def values(v):
        same=[save(f.eq(v,h)) for h in head]
        def ends(row):return save(one(*(allof(a,b) for a,b in zip(same,row))))
        return f.height([ends(row) for row in anywalk]),save(one(f.eq(v,s),*(ends(row) for row in rooted)))
    ranks,labels=zip(*(values(v) for v in ids))
    return cycle,labels[1],ranks,labels

@lru_cache(None)
def calc(ids,on):return walks(Values(),ids,on)

def build(n,rev):
    f=Terms(rev);p=f.emit;p('(set-logic QF_UFLIA)')
    def var(i,t):return f.decl(('z_' if rev else 'x_')+str(i),t)
    v=[var(i,'Int') for i in range(2*n+2)];on=[var('e'+str(i),'Bool') for i in range(n)]
    cycle,path,r,c=walks(f,v,on)
    # Independent relational specification: any numbering or forward-closed set.
    p('(declare-fun rank (Int) Int)');p('(declare-fun mark (Int) Bool)')
    def edges(A,k):return [f'(=> {b} ({k} {x} {y}))' for b,x,y in zip(on,A[2::2],A[3::2])]
    def order(A):return f.both(*edges(A,'<'))
    def cut(A):return f.both(A[0],f'(not {A[1]})',*edges(A,'=>'))
    def query(*args):
        p('(push 1)');p('(assert '+f.both(*args)+')');p('(check-sat)');p('(pop 1)')
    # For each symptom: two inhabited backgrounds, refutation, constructive converse,
    # and a polarity fault caught on a feasible background.
    for flag,pred,name,vec in [(cycle,order,'rank',r),(path,cut,'mark',c)]:
        witness=pred([f'({name} {x})' for x in v]);actual=pred(vec);neg=f'(not {flag})'
        # vectors are defined pointwise by equalities to the same list of heads and start
        query(flag,*on);query(neg,*on);query(flag,witness)
        query(neg,f'(not {actual})');query(neg,witness,*on)
    p('(reset)');return '\n'.join(f.lines)+'\n'

def stream():return ''.join(build(n,r) for n,r in product([2,6],[False,True]))
if __name__=='__main__':print(stream(),end='')
