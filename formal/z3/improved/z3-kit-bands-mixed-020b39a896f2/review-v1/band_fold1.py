"""Pointwise bands reduction over any finite list.
The interface to existing interval primitives is set membership. This does not
certify the Python runtime or any translation from text. Run in review-v1.
"""
from pathlib import Path as P
from hashlib import sha256
import sys
H=lambda b:sha256(b).hexdigest()
exe='1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5'

def generate():
 lines=['(set-logic QF_LIA)']; answers=[];emit=lines.append
 def test(label,expect,*qs):
  emit('; '+label);emit('(push 1)')
  for q in qs:emit('(assert '+q+')')
  emit('(check-sat)');emit('(pop 1)');answers.append(expect)
 def define(name,expr,t='Bool'):emit(f'(define-fun {name} () {t} {expr})')
 for n in ('n','l','h','x','a','b'):emit(f'(declare-const {n} Int)')
 for bit in ('seen','pair'):emit(f'(declare-const {bit} Bool)')
 # n counts *raw* prefix rows containing x. pair is the union of clipped
 # unordered pair intersections. seen is raw union. Any point can be outside.
 define('box','(<= l x h)');define('row','(<= a x b)')
 emit('(define-fun minus ((i Bool) (j Bool)) Bool (and box i (not j)))')
 emit('(define-fun inv ((m Int) (u Bool) (p Bool)) Bool (and (>= m 0) (= u (> m 0)) (= p (and box (> m 1)))))')
 emit('(define-fun mismatch ((m Int) (u Bool) (p Bool)) Bool (xor (or p (minus box u)) (and box (distinct m 1))))')
 define('before','(inv n seen pair)');define('count2','(+ n (ite row 1 0))','Int')
 define('union2','(or seen row)');define('extra','(minus seen (minus box row))');define('pairs2','(or pair extra)')
 define('ordered','(and (<= l h) (<= a b))'); sat='sat';no='unsat'
 test('empty prefix',no,'(not (inv 0 false false))')
 test('extend all pairs from previous union',no,'(xor extra (and box seen row))')
 test('append preserves complete invariant',no,'before','(not (inv count2 union2 pairs2))')
 test('readout for any prefix',no,'before','(mismatch n seen pair)')
 # Mutate each invariant component independently. Drop counter nonnegativity
 # only in induction: a negative prefix followed by a live row breaks it.
 test('negative count counterfeit',sat,'ordered','box','row','(= n (- 1))','(not seen)','(not pair)','(not (inv count2 union2 pairs2))')
 test('lost seen bit',sat,'ordered','box','(= n 1)','(not seen)','(not pair)','(mismatch n seen pair)')
 test('lost pair bit',sat,'ordered','box','(= n 2)','seen','(not pair)','(mismatch n seen pair)')
 emit('(assert before)');emit('(assert ordered)')
 test('live background clean',sat,'box','(= n 0)','row','(not (or pairs2 (minus box union2)))')
 test('possible gap',sat,'box','(= n 0)','(not row)','(minus box union2)')
 test('double through identical match',sat,'box','(= n 1)','row','pairs2')
 test('drop new pairs',sat,'box','(= n 1)','row','(mismatch count2 union2 pair)')
 test('drop old pairs',sat,'box','(= n 2)','(not row)','(mismatch count2 union2 extra)')
 test('forget to clip',sat,'(not box)','row','(= n 1)','(mismatch count2 union2 (or pair (and seen row)))')
 test('parity misses triple',sat,'box','row','(= n 2)','(distinct (= (mod count2 2) 0) (or pairs2 (minus box union2)))')
 test('omit gaps',sat,'box','(not row)','(= n 0)','(distinct pairs2 (and box (distinct count2 1)))')
 return tuple(('\n'.join(seq)+'\n').encode() for seq in (lines,answers))

def check(create):
 data,expected=generate();assert data==P('fold.smt2').read_bytes() and expected==P('fold.out').read_bytes()
 key=f'{H(data)} {H(expected)} {exe}\n'
 if create:
  with open('cache','x') as f:f.write(key)
 else:assert P('cache').read_text()==key
 print('bands fold',H(data),expected.splitlines().count(b'unsat'),'unsat',expected.splitlines().count(b'sat'),'sat')
if __name__=='__main__':sys.stdout.buffer.write(generate()[0])
