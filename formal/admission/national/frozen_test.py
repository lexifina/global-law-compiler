"""Offline controls for frozen_smt.py. In-memory changes bypass outer pin only."""
import frozen_smt as f
from itertools import product
from random import Random
from collections import Counter
c=Counter()

def edit(x,s):return dict(x,smt=s,sha256=f.sha(s.encode()))

def reject(label,x,e,reason,ie=False):
 try:f.record(x,e,ie)
 except ValueError as err:
  f.need(str(err)==reason,'wrong check '+label+': '+str(err));c[label]+=1;return
 raise ValueError('accepted '+label)

def receipts():
 for name,r,e in f.archives():
  ie=name.startswith('ie-')
  for key,x in r['runs'].items():
   s=x['smt'];dec,cs,extra=f.record(x,e,ie)
   reject('header',dict(x,sha256='0'*64),e,'header',ie)
   reject('disagree',dict(x,cvc5='sat'if x['z3']=='unsat'else'unsat'),e,'header',ie)
   if 'model' in x:
    m=x['model'];v=sorted(dec)[0]
    reject('bool',dict(x,model=m|{v:True}),e,'assignment',ie)
    if extra:reject('padding',dict(x,model=m|{sorted(extra)[0]:1}),e,'completion',ie)
    # Flip exactly one existing top-level predicate on every assignment.
    i=s.index('(assert ')+8;j=s.index('(check-sat)',i) if len(cs)==1 else s.index('(assert ',i)
    reject('flipped',edit(x,s[:i]+'(not '+s[i:j].rstrip()+')\n'+s[j:]),e,'false assertion',ie)
    f.record(edit(x,s[:i]+'(not (not '+s[i:j].rstrip()+'))\n'+s[j:]),e,ie);c['preserved']+=1
   elif f.refutes(dec,cs):
    c['refuted']+=1
    # Drop every assertion except a jointly satisfiable subset: only use if
    # a concrete witness (all zeros) confirms it.
    left=[a for a in cs if f.run(a,dict.fromkeys(dec,0))is True]
    f.need(not f.refutes(dec,left),'spurious');c['zero-subset']+=1

def attacks():
 h='(set-logic QF_LIA)\n(declare-fun x () Int)\n';t='(check-sat)\n'
 def mk(term):return edit(dict(z3='sat',cvc5='sat',model={'x':2}),h+'(assert '+term+')\n'+t)
 for term,reason in [ ('(let ((a!1 x) (a!2 a!1)) (= a!2 x))','reference'),
  ('(let ((a!1 1) (a!1 2)) (= a!1 x))','binder'), ('(ite true (= x 2) (= n 0))','reference'),
  ('(or true (= 1 true))','mixed'),('(and true x)','mixed'),('(+ 0 x)','non-boolean'),
  ('(= x 02)','reference'),('(= 4 (* x x))','linear'),('(= 1 (div x 2))','operator'),
  ('(= x x)) (exit) (assert (= x x)','command'),('(and true true);','alphabet'),
  ('(ite true true x)','ite'),('(= x (ite true 1 2))','false assertion')]:
  reject('syntax_or_value',mk(term),None,reason)
 f.record(mk('(let ((a!1 x) (a!2 (- x))) (and (= (- a!1 a!2) 4) (distinct a!2 x)))'))
 x=mk('(= x 2)')
 for p,r in [(x['smt']+t,'command'),(h+h[h.index("(declare"):]+t,'name'),(x['smt']+')','extra close')]:
  reject('frame',edit(x,p),None,r)

def cuts():
 # Bounded independent decisions for random mixed-sign two-variable systems,
 # all integer pairs within the asserted box; incomplete allowed in one direction.
 rng=Random(9001);vs=['v','x1'];terms=[dict(zip(vs,p))for p in product(range(-4,5),repeat=2)]
 for _ in range(1200):
  rows=[['<=',v,'4']for v in vs]+[['>=',v,['-','4']]for v in vs]
  for i in range(rng.randint(1,6)):
   def num():
    n=rng.randrange(-7,8);return ['-',str(-n)]if n<0 else str(n)
   def mul(v):
    k=num();return ['*',k,v]if type(k)is str else ['-',['*',k[1],v]]
   rows.append([rng.choice(['=','<','>','<=','>=']),['+',*map(mul,vs)],num()])
  sat=any(all(f.run(row,m)for row in rows)for m in terms)
  no=f.refutes(set(vs),rows);f.need(not(no and sat),'bad refutation')
  c['sat-grid'if sat else 'no-grid'if no else 'open-grid']+=1

if __name__=='__main__':
 attacks();cuts();receipts();print(dict(c))
