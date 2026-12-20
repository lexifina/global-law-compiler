"""Nearest distinguishing test for two unary Int bands.
[l,h), top=True means no upper bound. Empty/reversed bands are meaningful.
Diagnostics only. SMT certificate generator and plain evaluator share selection.
"""
from band_budget1 import Int,SMT
from hashlib import sha256
class E:
 def __init__(self,smt):
  self.op=SMT if smt else Int
  self.smt=smt
 def call(self,f,g,*a):return '('+f+' '+' '.join(map(str,a))+')' if self.smt else g(*a)
 def land(self,*a):return self.call('and',lambda *z:all(z),*a)
 def lor(self,*a):return self.call('or',lambda *z:any(z),*a)
 def ite(self,t,x,y):return self.call('ite',lambda b,i,j:i if b else j,t,x,y)
 def lt(self,x,y):return self.call('<',lambda a,b:a<b,x,y)
 def no(self,x):return self.call('not',lambda v:not v,x)
 def key(self,x,a):
  # even for equal distances, lower point wins
  o=self.op;d=o.sub(o.mx(x,a),o.mn(x,a))
  return o.add(o.add(d,d),self.ite(self.lt(a,x),1,0))
 def choose(self,p,q,a):
  b,x=p;c,y=q
  take=self.land(b,self.lor(self.no(c),self.lt(self.key(x,a),self.key(y,a))))
  return self.lor(b,c),self.ite(take,x,y)
 def best(self,l,h,t,a):
  o=self.op;x=o.mx(l,a)
  return self.lor(t,self.lt(l,h)),self.ite(t,x,o.mn(x,o.sub(h,1)))
 def minus(self,A,B,a,broken=False):
  l,h,t=A;m,n,u=B;o=self.op
  left=self.best(l,self.ite(t,m,o.mn(h,m)),False if not self.smt else 'false',a)
  ok,x=self.best(o.mx(l,n),h,t,a)
  if broken:return left
  return self.choose(left,(self.land(self.no(u),ok),x),a)
 def xor(self,A,B,a):return self.choose(self.minus(A,B,a),self.minus(B,A,a),a)
plain=E(False)
def solve(A,B,a):
 assert type(a)is int and all(type(l)is type(h)is int and type(t)is bool for l,h,t in (A,B))
 ok,x=plain.xor(A,B,a);return x if ok else None

def certificate():
 # arbitrary A,B,anchor a, challenger w. No ordering or nonempty premises.
 s=E(True);A=('l','h','t');B=('m','n','u');a='a'
 lines=['(set-logic QF_LIA)']+[f'(declare-const {k} {v})'for k,v in zip('lhmntuaw',['Int']*4+['Bool']*2+['Int']*2)]
 lines+=['(define-fun left ((i Int)) Bool (and (<= l i) (or t (< i h))))',
         '(define-fun right ((i Int)) Bool (and (<= m i) (or u (< i n))))',
         '(define-fun dist ((i Int)) Int (ite (< i a) (- a i) (- i a)))']
 checks=[]
 for name,(ok,x),goal in [('delta',s.xor(A,B,a),'(xor (left i) (right i))'),('short',s.choose(s.minus(A,B,a,True),s.minus(B,A,a),a),'(xor (left i) (right i))')]:
  p=['(push 1)',f'(define-fun ok () Bool {ok})',f'(define-fun x () Int {x})',f'(define-fun goal ((i Int)) Bool {goal})']
  # strict challenger in lexicographic (distance, value), independent of doubled key
  checks0=[('reports witness','(and ok (not (goal x)))','unsat'),('complete','(and (goal w) (not ok))','unsat'),('optimal','(and ok (goal w) (or (< (dist w) (dist x)) (and (= (dist w) (dist x)) (< w x))))','unsat'),('hit','ok','sat'),('miss','(not ok)','sat')]
  if name=='short': checks0=[('lost right tail','(and (goal w) (not ok))','sat')]
  for label,prop,q in checks0:
   stmt=f'(assert {prop})';checks.append(dict(name=name+':'+label,sha256=sha256(('\n'.join(lines[:12]+p[1:]+[stmt])).encode()).hexdigest(),expected=q))
   lines_i=['(push 1)',stmt,'(check-sat)','(pop 1)']
   if label==checks0[0][0]:lines+=p
   lines+=lines_i
  lines+=['(pop 1)']
 assert plain.choose(plain.minus((0,0,True),(0,1,False),1,True),plain.minus((0,1,False),(0,0,True),1),1)[0] is False and solve((0,0,True),(0,1,False),1)==1
 return ('\n'.join(lines)+'\n').encode(),checks
if __name__=='__main__':
 import sys
 sys.stdout.buffer.write(certificate()[0])
