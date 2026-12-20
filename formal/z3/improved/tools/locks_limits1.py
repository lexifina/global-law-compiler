"""proofimp-z3-20261217-2030
Sensitivity of singleton comparisons when pins and observation bounds are released.
General software test only. No statutory input or legal scope assertion.
"""
from share_window1 import Cache,wire,H
from clipcount1 import profile
from limits1 import run
from functools import lru_cache
assert __debug__

def theory():
 # Flags i,j enforce the lower/upper observation bound. m,n,o,r freeze a,b,c,d.
 db=Cache(); names='lhpqijmnorabcdx'
 on=lambda k:f'(= {k} 1)'
 neg=lambda v:f'(not {v})'
 And=lambda *vs:'(and '+' '.join(vs)+')'
 Or=lambda *vs:'(or '+' '.join(vs)+')'
 pick=lambda g,u,v:f'(ite {g} {u} {v})'
 eq=lambda u,v:f'(= {u} {v})'
 base=['(< l h)','(<= l p h)','(<= l q h)']+[f'(<= 0 {s} 1)' for s in 'ijmnor']
 def good(a,b,c,d):
  return And(f'(<= {a} {b})',f'(<= {c} {d})',*(f'(=> {on(k)} {eq(t,u)})' for k,t,u in zip('mnor',(a,b,c,d),'ppqq')))
 room=lambda x:And(Or(neg(on('i')),f'(<= l {x})'),Or(neg(on('j')),f'(<= {x} h)'))
 def value(a,b,c,d,x):return f'(- (ite (<= {a} {x} {b}) 1 0) (ite (<= {c} {x} {d}) 1 0))'
 def changed(a,b,c,d,x):return And(room(x),neg(eq(value(a,b,c,d,x),value(*'ppqq',x))))
 # Once equality is true, changing the table is the same as making a hit.
 cases=[]
 for index,(k,t,op) in enumerate(zip('mnor','ppqq','-+-+')):
  step=f'({op} {t} 1)'; v=list('ppqq'); v[index]=step
  cases.append((And(neg(on(k)),room(step)),And(good(*v),changed(*v,step))))
 can=Or(*(a for a,b in cases)); tests=[('background',[good(*'abcd'),room('x')],'sat'),
  ('no other change',[good(*'abcd'),changed(*'abcdx'),neg(can)],'unsat'),
  ('one step suffices',[Or(*(And(a,neg(b)) for a,b in cases))],'unsat')]
 # When initially distinct, hit flips iff the clips can coincide. If any pin
 # remains its own mark is in the clip; conflicting extents force a private mark.
 s=pick(on('m'),'p',pick(on('o'),'q','l')); e=pick(on('n'),'p',pick(on('r'),'q','h'))
 fits=good(s,e,s,e)
 tests += [('construct common',[fits,Or(neg(room(s)),neg(room(e)))],'unsat'),
  ('miss impossible',[good(*'abcd'),neg(fits),eq(value(*'abcd','p'),'0'),eq(value(*'abcd','q'),'0')],'unsat'),
  ('common has no hit',[fits,neg(eq(value(s,e,s,e,'x'),'0'))],'unsat')]
 # Identical pinned input except i. A starts at 1; B ends at 0 but its start is free.
 edge=['(= l q 0)','(= h 2)','(= p 1)','(= m n r j 1)','(= o 0)',good(*'abcd'),changed(*'abcdx')]
 tests += [('retain floor',edge+[on('i')],'unsat'),('erase floor',edge+['(= i 0)','(= c x (- 1))'],'sat'),
  ('tie incorrectly',edge+['(= i 0)','(= c d)'],'unsat')]
 db.section('release','Int',names,base,tests)
 return db

def fixes(z,w,m):
 return w[0]<=w[1] and w[2]<=w[3] and all(not (m>>j&1) or t==u for j,(t,u) in enumerate(zip(z,w,strict=True)))

def tied(w):return w[0]==w[1] and w[2]==w[3]
def hit(r):return any(r)

@lru_cache(None)
def experiment(l,h,p,q,erase,m):
 assert l<=p<=h and l<=q<=h and l<h and erase in range(4) and m in range(16)
 # The expanded box is a Boolean test oracle, NOT a count over unbounded inputs.
 L=l-int(bool(erase&1));U=h+int(bool(erase&2));z=(p,p,q,q);start=run(L,U,*z)
 assert hit(start)==(p!=q)
 def check(w,flip):
  assert fixes(z,w,m) and min(w)>=L and max(w)<=U
  val=run(L,U,*w);assert val!=start and (not flip or hit(val)!=hit(start))
 # Directed table: if any change possible, change a single endpoint by one.
 table=None
 for i in range(4):
  w=list(z);w[i]+=1 if i%2 else -1
  if not (m>>i&1) and L<=w[i]<=U:
   table=tuple(w);check(table,False);break
 if p==q:flip=table
 else:
  s=p if m&1 else q if m&4 else l
  e=p if m&2 else q if m&8 else h
  flip=(s,e,s,e) if fixes(z,(s,e,s,e),m) else None
 if flip:check(flip,True)
 # Compare independently with intersection and product counts from clipcount1.
 common,distinct,_,_=profile(L,U,z,m)
 assert bool(common if p!=q else distinct)==bool(flip)
 # All possible pairs force the same table iff neither side has a second choice:
 # holding its counterpart still, changing either clipped set changes signed membership.
 assert (common+distinct>1)==bool(table)
 # In the tied experiment, releasing only one endpoint of a mark cannot move it.
 shifted=None
 if not m&3 or not m&12:
  k=0 if not m&3 else 2; v=z[2-k]
  u=v if p!=q else (l if v!=l else h)
  w=list(z);w[k:k+2]=[u,u];shifted=tuple(w);check(shifted,True);assert tied(shifted)
 assert (not shifted)==bool(m&3 and m&12)
 return flip,table,shifted
