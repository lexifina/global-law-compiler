"""Conditional integer-window diagnostic.
Two closed elapsed bands, free endpoints; a second event at x in [0,h] releases
scheduling. Distinguish release from resetting band A. Not a counting rule.
"""
from share_window1 import Cache
from impossible1 import meet
from limits1 import Ints,Terms
assert __debug__

def day(op,a,c,x,reset):
 return op.hi(c,f'(+ {a} {x})' if reset and op==Terms else a+x if reset else op.hi(a,x))

def thresholds(a,b,c,d,reset):
 if any(type(x)!=int for x in [a,b,c,d]) or not(0<=a<=b and 0<=c<=d):raise ValueError
 if meet(0,max(b,d),a,b,c,d) is None:return None
 return (min(b,d)-a,d-a) if reset else (min(b,d),)*2

def suite():
 db=Cache()
 base=['(<= 0 a)','(<= a b)','(<= 0 c)','(<= c d)','(<= 0 x)','(<= x h)']
 for reset in [False,True]:
  name='reset A' if reset else 'common origin'
  def ok(t,z):
   elapsed=f'(- {t} {z})' if reset else t
   return f'(and (>= {t} {z}) (<= a {elapsed}) (<= {elapsed} b) (<= c {t}) (<= {t} d))'
  common=['(<= a d)','(<= c b)']
  allx=(common[1:] if reset else common)+(['(<= (+ h a) d)'] if reset else ['(<= h b)','(<= h d)'])
  fixed=allx+(['(<= (+ h a) b)'] if reset else [])
  def neg(f):return '(not (and '+' '.join(f)+'))'
  def last(z):return day(Terms,'a','c',z,reset)
  # Necessary via 0 and h. Sufficient by constructive schedules at arbitrary x.
  cases=[('background',[],'sat'),('adaptive necessity',[ok('u','0'),ok('v','h'),neg(allx)],'unsat'),
         ('adaptive witness',allx+['(not '+ok(last('x'),'x')+')'],'unsat'),
         ('uniform necessity',[ok('u','0'),ok('u','h'),neg(fixed)],'unsat'),
         ('uniform witness',fixed+['(not '+ok(last('h'),'x')+')'],'unsat'),
         ('earliest',[ok('u','x'),f"(< u {last('x')})"],'unsat'),
         ('uniform versus adaptive',allx+[neg(fixed)],'sat' if reset else 'unsat')]
  # Remove a feasibility conjunct, not a syntactic subterm. Force each omission to matter.
  for strategy,criteria in [('adaptive',allx),('uniform',fixed)]:
   for i,term in enumerate(criteria):
    cases.append((strategy+' drop '+term,criteria[:i]+criteria[i+1:]+['(not '+term+')'],'sat'))
  db.section(name,'Int','abcdhuvx',base,cases)
 return db
