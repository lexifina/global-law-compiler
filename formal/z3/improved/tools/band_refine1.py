"""Hidden disjoint refinements of two closed rows.
Relative coordinates: last guaranteed left tick 0, first guaranteed right s.
Probe replies L/empty/R. No units inferred. No dependency on legal readings.
"""
import sys,hashlib
from pathlib import Path
from functools import lru_cache
H=lambda b:hashlib.sha256(b).hexdigest()
def probe(p,q,x):return 'L' if x<=p else 'R' if x>=q else '-'
def mid(l,h):return (l+h)//2

def decide(s,oracle,pivot=mid):
 assert type(s)==int and s>=1
 l,h=0,s;trace=[]
 while h-l>1:
  x=pivot(l,h);assert l<x<h
  t=oracle(x);trace.append((x,t))
  if t=='-':return x,trace
  if t=='L':l=x
  elif t=='R':h=x
  else:raise ValueError('invalid probe')
 return None,trace

@lru_cache(None)
def summary(s):
 assert type(s)==int and s>=1
 # Adversary on the rightmost clean cut (always take larger, right half).
 x,path=decide(s,lambda x:'L');depth=(s-1).bit_length()
 assert x is None and depth==len(path) and 1<<depth>=s and (depth==0 or 1<<(depth-1)<s)
 return dict(scale=s,worst=depth,fixed=s-1,clean_path=path)

def plan():
 t=['(set-logic QF_LIA)'];E=t.append;expected=[]
 for n in 'slhpqrxk':E(f'(declare-const {n} Int)')
 def D(n,b,ty='Bool'):E(f'(define-fun {n} () {ty} {b})')
 def test(label,sign,*qs):
  E('; '+label);E('(push 1)')
  for a in qs:E(f'(assert {a})')
  E('(check-sat)');E('(pop 1)');expected.append(sign)
 # j varies over the full integer line. 0/1/2 denote L/empty/R.
 E('(define-fun ans ((a Int) (b Int) (j Int)) Int (ite (<= j a) 0 (ite (>= j b) 2 1)))')
 D('clean','(= q (+ p 1))');D('inside','(and (< 0 x) (< x s))')
 D('live','(<= 0 l p (- q 1) (- h 1) (- s 1))')
 D('m','(div (+ l h) 2)','Int');D('step','(> (- h l) 1)')
 D('left','(= (ans p q m) 0)');D('right','(= (ans p q m) 2)')
 D('lo','(ite left m l)','Int');D('hi','(ite right m h)','Int')
 no='unsat';yes='sat'
 E('(assert (>= s 1))');E('(assert (<= 0 p (- q 1) (- s 1)))')
 test('clean background',yes,'clean','step','live')
 test('gap background',yes,'(not clean)','live','step')
 test('coarse points reveal nothing',no,'(not inside)','(distinct (ans p q x) (ans 0 1 x))')
 test('gap iff bad tick at p+1',no,'(xor (not clean) (= 1 (ans p q (+ p 1))))')
 test('initial bracket',no,'(= l 0)','(= h s)','(not live)')
 test('successive live ends imply clean',no,'live','(not step)','(not clean)')
 test('pivot interior',no,'live','step','(not (< l m h))')
 test('returned witness',no,'live','step','(not (or left right))','(not (< p m q))')
 test('preserve bracket',no,'live','step','(or left right)','(not (<= l lo p (- q 1) (- hi 1) (- h 1)))')
 test('shrink for any capacity 2k',no,'live','step','(or left right)','(<= (- h l) (* 2 k))','(> (- hi lo) k)')
 # If two clean transcripts agree at a query, their cross pair agrees there too.
 D('A','(ans p (+ p 1) x)','Int');D('B','(ans (- q 1) q x)','Int')
 test('no empty reply on clean',no,'(= A 1)')
 test('two clean states can hide a gap at all common replies',no,'(not clean)','(= A B)','(distinct A (ans p q x))')
 test('skipped fine point indistinguishable',no,'(= q (+ p 2))','(distinct x (+ p 1))','(distinct A (ans p q x))')
 test('independent row end shifts must stay ordered',yes,'(<= 0 r)','(<= r p)','(<= p s)','(<= r s)','(= r p)','inside','(= x r)')
 test('stopping one early misses a singleton gap',yes,'live','(= (- h l) 2)','(not clean)')
 test('floor half capacity false on odd widths',yes,'live','step','left','(> (- hi lo) (div (- h l) 2))')
 test('fixed middle alone fails even with both sentinels',yes,'(= s 4)','(= p 0)','(= q 2)','(= l 0)','(= h s)','right','(not clean)')
 return tuple(('\n'.join(seq)+'\n').encode() for seq in (t,expected))

def check():
 b,a=plan();assert Path('refine.smt2').read_bytes()==b and Path('refine.out').read_bytes()==a
 assert Path('refine.cache').read_text()==H(b)+' '+H(a)+' 1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5\n'
 print('refinement',H(b),a.splitlines().count(b'sat'),'sat',a.splitlines().count(b'unsat'),'unsat')
if __name__=='__main__':sys.stdout.buffer.write(plan()[0])
