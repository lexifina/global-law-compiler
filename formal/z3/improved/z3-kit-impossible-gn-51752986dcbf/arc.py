"""conditional representation regression, not law.
0 <= a,b,x < p; a != b. i,j signify omission of the first, last tick.
One shared QF_LIA script; cache identity covers all declarations and queries.
"""
import sys,hashlib,json,re
from pathlib import Path
sys.path.insert(0,'../tools')
from impossible1 import meet,Z3
assert __debug__
H=lambda b:hashlib.sha256(b).hexdigest()
names='p a b x i j'
# Lift elapsed distance independently of the split representation.
base='''(set-logic QF_LIA)
'''+''.join(f'(declare-const {n} Int)\n' for n in names.split())+'''(assert (and (>= p 2) (<= 0 a) (< a p) (<= 0 b) (< b p) (distinct a b) (<= 0 x) (< x p)))
(assert (and (<= 0 i) (<= i 1) (<= 0 j) (<= j 1)))
(define-fun forward ((y Int)) Int (ite (>= y a) (- y a) (+ (- y a) p)))
(define-fun lifted () Bool (and (<= i (forward x)) (<= (+ (forward x) j) (forward b))))
(define-fun left () Bool (<= (+ a i) x))
(define-fun right () Bool (<= (+ x j) b))
(define-fun line () Bool (and left right))
(define-fun split () Bool (ite (< b a) (or left right) line))
'''
tests=[('background','sat','true'),('equivalence','unsat','(distinct split lifted)'),
       ('line-clean','unsat','(and (< a b) (distinct line lifted))'),
       ('line-fault','sat','(and (> a b) (= i 1) (= j 1) (distinct line lifted))'),
       ('miss-every-policy','sat','(and (> a b) (= x 0) (< x b) (not line) lifted)'),
       ('adjacent-open','unsat','(and (= (forward b) 1) (= i 1) (= j 1) lifted)'),
       ('omit-first','sat','(and (= i 1) (= x a) (not lifted))'),
       ('omit-last','sat','(and (= j 1) (= x b) (not lifted))')]
def stream():
 s=base
 for k,v,c in tests:
  s+=f'(push 1)\n(assert {c})\n(check-sat)\n'
  if v=='sat':s+=f'(get-value ({names}))\n'
  s+='(pop 1)\n'
 return s.encode('ascii')

def evaluate(p,a,b,x,i,j):
 assert p>=2 and a!=b and all(0<=z<p for z in (a,b,x)) and {i,j}<={0,1}
 arc=i<=(x-a)%p<=(b-a)%p-j
 parts=[a+i<=x,x<=b-j]
 assert arc==(any(parts) if a>b else all(parts))
 return arc,all(parts)

def replay(out):
 results=[];it=iter(out.decode('ascii').splitlines())
 for k,v,c in tests:
  assert next(it)==v
  rec=dict(case=k,answer=v)
  if v=='sat':
   s=next(it)
   while s.count('(')>s.count(')'):s+=' '+next(it)
   pairs=re.findall(r'\(([a-z]) (\d+)\)',s);assert ' '.join(n for n,d in pairs)==names
   z=[int(d) for n,d in pairs];p,a,b,x,i,j=z;arc,line=evaluate(*z)
   assert {'background':True,'line-fault':a>b and i==j==1 and arc and not line,
    'miss-every-policy':a>b>x==0 and not line and all(evaluate(p,a,b,x,l,r)==(True,False) for l in range(2) for r in range(2)),
    'omit-first':i==1 and x==a and not arc,'omit-last':j==1 and x==b and not arc}[k]
   rec['example']=f'Period {p}, from {a} to {b} forward; omit first={bool(i)}, last={bool(j)}. Tick {x} in arc={arc}, in line={line}.'
  results.append(rec)
 assert next(it,None)==None
 return results

def receipts():
 rows=[]
 for r in map(json.loads,open('spans.jsonl')):
  if not r.get('context'):continue
  a,b=[v['value'] for v in r['operands']];lo,h=r['synthetic_box'];p=24 # scenario clock, NOT sourced from synthetic cap
  assert meet(lo,h,a,h,lo,b)==None and a>b
  for i in range(2):
   for j in range(2):
    ticks=[x for x in range(p) if evaluate(p,a,b,x,i,j)[0]]
    walk=[(a+d)%p for d in range(i,p-a+b+1-j)]
    assert sorted(walk)==ticks and min(ticks)==0
    rows.append(dict(id=r['id'],scenario_period=p,start=a,end=b,omit_first=i,omit_last=j,line=[],arc=ticks))
 assert len(rows)==8
 return rows
if __name__=='__main__':
 if sys.argv[1:]==['emit']:sys.stdout.buffer.write(stream())
 else:
  assert sys.argv[1:]==['check'] and stream()==Path('arc.smt2').read_bytes()
  out=Path('arc.out').read_bytes()
  print(json.dumps(dict(z3=Z3,script=H(stream()),output=H(out),results=replay(out),cases=receipts()),sort_keys=True))
