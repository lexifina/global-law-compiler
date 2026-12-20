"""proofimp-z3-20261217-1220
Sensitivity diagnostic, not a statutory model. Adapt peer_cover1.Batch for typed variables.
"""
from fractions import Fraction as F
from itertools import product
from hashlib import sha256
import json
assert __debug__
wire=lambda o:json.dumps(o,sort_keys=True,separators=(',',':')).encode()
H=lambda b:sha256(b).hexdigest()
class Cache:
 def __init__(self):self.db={};self.data='(set-logic QF_LIRA)\n'
 def section(self,name,sort,names,base,tests):
  decl=''.join(f'(declare-const {x} {sort})\n' for x in sorted(names))
  def emit(xs):return ''.join('(assert '+x+')\n' for x in sorted(set(xs)))
  block=''
  for label,body,want in tests:
   key=H(('QF_LIRA\n'+decl+emit(base+body)).encode())
   if key not in self.db:
    self.db[key]=dict(expected=want,users=[],ordinal=len(self.db));block+='(push 1)\n'+emit(body)+'(check-sat)\n(pop 1)\n'
   assert self.db[key]['expected']==want
   self.db[key]['users'].append([name,label])
  if block:self.data+='(push 1)\n'+decl+emit(base)+block+'(pop 1)\n'
 def answers(self):return ''.join(v['expected']+'\n' for v in self.db.values()).encode()

def first(lo,hi):
 # Scan until all feasible signatures appear. Stop must never certify infeasibility.
 assert 0<lo<hi<=1
 found={}
 for n in range(1,65):
  for p in range(1,n+1):
   for c in range(1,p+1):
    for y in range(c+1):
     bits=''.join('1' if lo<=F(y,d)<hi else '0' for d in (n,p,c))
     found.setdefault(bits,[n,p,c,y])
  if len(found)==7:
   assert '101' not in found;return found
 raise ValueError('diagnostic enumeration incomplete')

def compare(t,d,op):return f'({op} (* {t.denominator} y) (* {t.numerator} {d}))'
def not_(g):return f'(not {g})'
def pins(vals):return [f'(= {a} {b})' for a,b in zip('npcy',vals,strict=True)]
def window(db,key,lo,hi):
 lower=lambda d:compare(lo,d,'>=');upper=lambda d:compare(hi,d,'<')
 hit=lambda d:f'(and {lower(d)} {upper(d)})'
 box=['(>= n p)','(>= p c)','(>= c 1)','(>= y 0)','(<= y c)']
 tests=[('background',pins([1,1,1,0]),'sat')]; result={}
 for bits,w in first(lo,hi).items():
  n,p,c,y=w;assert n>=p>=c>=1 and 0<=y<=c
  goals=[hit(d) if b=='1' else not_(hit(d)) for b,d in zip(bits,'npc')]
  tests.extend([(bits+' attained',goals+pins(w),'sat'),(bits+' smaller',goals+[f'(< n {n})'],'unsat')])
  # Equivalent disjoint cells: absent, abstaining, opposed, in favour.
  vals=[n-p,p-c,c-y,y];assert min(vals)>=0 and sum(vals)==n
  ok=[name for name,b in zip(['all members','attendees','voters'],bits) if b=='1']
  result[bits]=dict(least_members=n,cells=vals,example=w,replay=f'{n} members, {p} attend, {c} vote and {y} say yes. Counting the yes share among '+(' and '.join(ok) or 'none of the three groups')+f' puts it in [{lo},{hi}); no other denominator here does.')
 tests.append(('101 full',[hit('n'),not_(hit('p')),hit('c')],'unsat'))
 for t,op1,op2 in [(lo,'>=','>'),(hi,'<','<=')]:
  w=pins([t.denominator]*3+[t.numerator]);ctr=hit('p')
  mutant=f'(and {compare(lo,"p",op2)} {upper("p")})' if t==lo else f'(and {lower("p")} {compare(hi,"p",op2)})'
  tests.extend([(op1+' tie clean',w+[ctr],'sat' if t==lo else 'unsat'),(op1+' tie changed',w+[mutant],'unsat' if t==lo else 'sat')])
 db.section(key,'Int','npcy',box,tests)
 # Inclusion-minimal clash for 101 even without domain restrictions. Not minimum-cardinality claim.
 core=box[:2]+[lower('n'),upper('c'),not_(hit('p'))]
 db.section(key,'Int','npcy',[],[('101 reduced',core,'unsat')]+[(f'omit {k}',core[:k]+core[k+1:],'sat') for k in range(len(core))])
 return dict(signatures=result,excluded='101',reduced_core=core)

def strict_min(db,key,lo,hi):
 # If every member votes, compare minimum populations for [lo,hi) and (lo,hi).
 # Farey mediant gives an interior witness and thus a finite upper bound for enumeration only.
 assert 0<lo<hi<=1
 out={};tests=[]
 for op in ['>=','>']:
  n,y=next((n,y) for n in range(1,lo.denominator+hi.denominator+1) for y in range(n+1)
           if (lo<F(y,n)<hi or (op=='>=' and lo==F(y,n))))
  body=[compare(lo,'n',op),compare(hi,'n','<')];xx=[f'(= n {n})',f'(= y {y})']
  tests.extend([(op+' attainable',body+xx,'sat'),(op+' smaller',body+[f'(< n {n})'],'unsat')])
  out[op]=dict(n=n,y=y,replay=f'{y} yes out of {n} voting gives {F(y,n)}, which is '+('at least ' if op=='>=' else 'more than ')+f'{lo} and below {hi}.')
 db.section(key,'Int','ny',['(>= n 1)','(>= y 0)','(<= y n)'],tests)
 return out
