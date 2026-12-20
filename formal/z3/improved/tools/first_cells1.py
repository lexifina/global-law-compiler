"""QF sanity lemmas for sample selection, not SMT validation or law.
Integer open cells written inclusively after moving past a cut. Direction -1
anchors at an upper end, +1 at a lower end. Last bound optional (tails).
"""
import hashlib

def plan():
 out=['(set-logic QF_LIRA)'];index=[];seen=set()
 def emit(line):out.append(line)
 def declare(names,s):
  for name in names.split():emit(f'(declare-const {name} {s})')
 declare('a b x y d','Int');declare('l r t','Real');declare('bounded','Bool')
 common='(and (or (= d 1) (= d (- 1))) (or (not bounded) (<= a b)))'
 emit(f'(assert {common})')
 def ask(name,formula,result):
  h=hashlib.sha256((' '.join(out[0:11])+' '+' '.join(formula.split())).encode()).hexdigest();assert h not in seen
  seen.add(h);index.append(dict(key=h,name=name,expect=result))
  emit(f'(push 1)\n(assert {formula})\n(check-sat)\n(pop 1)')
 def test(name,bg,ok,bad):
  ask(name+'/background',bg,'sat')
  ask(name+'/counterexample',f'(and {bg} (not {ok}))','unsat')
  ask(name+'/fault',f'(and {bg} (not {bad}))','sat')
 def inside(z):return f'(ite (= d 1) (and (>= {z} a) (=> bounded (<= {z} b))) (and (<= {z} b) (=> bounded (>= {z} a))))'
 p='(ite (= d 1) a b)';n=f'(+ {p} d)'
 def ordered(second):
  # closer of x and y maps to anchor; equal points map to anchor together
  return f'''(let ((i (ite (ite (= d 1) (<= x y) (>= x y)) {p} {second}))
 (j (ite (ite (= d 1) (<= y x) (>= y x)) {p} {second})))
 (and {inside('i')} {inside('j')} (= (< x y) (< i j)) (= (= x y) (= i j))))'''
 test('pair-ranks',f'(and {inside("x")} {inside("y")})',ordered(n),ordered(p))
 def residue(period):
  z=f'(ite (= d 1) (+ a (mod (- a) {period})) (- b (mod b {period})))'
  v=f'(ite (= (mod x 100) 0) {z} (ite (= (mod {p} 100) 0) {n} {p}))'
  return f'(let ((w {v})) (and {inside("w")} (= (= (mod w 100) 0) (= (mod x 100) 0))))'
 test('zero-residue',inside('x'),residue(100),residue(99))
 test('open-real','(and (< l t) (< t r))','(and (< l (/ (+ l r) 2)) (< (/ (+ l r) 2) r))','(< (+ l 1) r)')
 return ('\n'.join(out)+'\n').encode(),index
