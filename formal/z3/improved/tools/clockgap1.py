"""Two inclusive elapsed caps in a common unit.
Conditional diagnostic only. Solve over ALL nonnegative real origins u,v and
caps a,b. Event must be at or after both origins. Compare real event time vs
observations at whole ticks of a fixed external clock (not elapsed rounding).
"""
from fractions import Fraction as F
import hashlib,sys,json
from impossible1 import Z3,meet
assert __debug__
H=lambda b:hashlib.sha256(b).hexdigest()
def first(a,b,u,v):
    # First whole timestamp that is admissible under A but late under B.
    if any(type(k) not in (int,F) or k<0 for k in (a,b,u,v)):raise ValueError
    from math import floor,ceil
    x=max(ceil(u),floor(v+b)+1)
    return x if x<=u+a else None

def suite():
    pre=['(set-logic QF_LRA)']+[f'(declare-const {s} {t})' for t,ss in [('Real','abuvt'),('Real','ijx')] for s in ss]
    # i,j are floor of the two deadlines. Test them against elapsed durations,
    # not another deadline comparator. Nonnegative caps are inclusive.
    d,e='(+ a u)','(+ b v)'
    def AND(*xs):return '(and '+' '.join(xs)+')'
    def neg(x):return '(not '+x+')'
    def ok(z):return AND(f'(>= {z} u)',f'(>= {z} v)',f'(<= (- {z} u) a)',f'(> (- {z} v) b)')
    for k in 'abuv':pre.append(f'(assert (>= {k} 0))')
    for k,z in [('i',d),('j',e)]:pre.append(f'(assert (and (<= {k} {z}) (< {z} (+ {k} 1))))')
    # Sound real relaxation: integer x cannot be strictly between k and k+1.
    # Include the corresponding cut for both floor variables. UNSAT transfers
    # to integer instances; every SAT example must separately pass integrality.
    for k in 'ij':pre.append(f'(assert (or (<= x {k}) (>= x (+ {k} 1))))')
    pre.append('(assert (or (<= i j) (>= i (+ j 1))))')
    real=f'(> {d} {e})';ticks=AND('(> i j)','(>= i u)'); naive='(> i j)'
    q=[]
    def test(name,expect,*parts):q.append((name,expect,AND(*parts)))
    S,U='sat','unsat';same='(= u v)';whole=AND(f'(= i {d})',f'(= j {e})')
    test('background',S,'(= i 0)','(= j 0)','(= x i)')
    test('real_necessary',U,ok('t'),neg(real))
    test('real_witness',U,real,neg(ok(d)))
    test('tick_necessary',U,ok('x'),neg(ticks))
    test('tick_witness',U,ticks,neg(ok('i')))
    test('common_origin',U,same,f'(xor {real} (> a b))')
    test('integral_deadlines',U,whole,f'(xor {real} {ticks})')
    test('rounded_without_start',S,naive,neg(ticks),'(= a 0)','(= i 1)','(= j 0)','(= x i)')
    test('catch_missing_start',U,naive,neg(ticks),'(>= a 1)')
    test('clean_equal',U,same,'(= a b)',ok('t'))
    test('equal_but_shifted',S,'(= a b)','(>= a 1)','(< u 1)','(< v 1)',real,neg(ticks),ok('t'),'(= i 1)','(= j 1)','(= x i)')
    test('reversed_origin',S,'(< a b)',ok('x'),'(= i 2)','(= j 1)','(= x i)')
    # Missed positive difference has no minimum: with equal integer caps and
    # 0<origin gap<1, origin B zero, shrink the gap by half and repeat.
    test('half_gap',U,'(> u 0)','(< u 1)','(= v 0)','(= a b)','(= b j)',
         '(let ((w (/ u 2))) (not (and (< 0 w) (< w u) (> (+ a w) b) (< (+ a w) (+ j 1)))))')
    return pre,q

def stream():
    pre,qs=suite();seen={};order=[]
    for name,expect,form in qs:
        key=H(('\n'.join(pre)+'\n'+form).encode());order.append((name,key))
        if key in seen:assert seen[key][0]==expect
        else:seen[key]=(expect,form)
    out=pre[:]
    for expect,form in seen.values():
        out+=['(push 1)',f'(assert {form})','(check-sat)']
        if expect=='sat':out+=['(get-value (a b u v t i j x))']
        out+=['(pop 1)']
    return ('\n'.join(out)+'\n').encode(),seen,order
if __name__=='__main__':
    smt,seen,order=stream()
    if sys.argv[1:]==['smt']:sys.stdout.buffer.write(smt)
    else:
        assert sys.argv[1:]==['pred']
        print(json.dumps(dict(z3=Z3,stream=H(smt),tests=[(n,k,seen[k][0]) for n,k in order]),sort_keys=True))
