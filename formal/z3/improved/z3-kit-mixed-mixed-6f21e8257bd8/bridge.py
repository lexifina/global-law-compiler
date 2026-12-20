"""Internal software checks only.
Two binary, total, adjacent classifications with a constant priority per side.
A disagreement of the active winners is exactly a clipped difference iff tied
(or the difference is empty); no passage from that to a legal claim.
"""
from pathlib import Path as P
from hashlib import sha256
from limits1 import Terms,Ints,both
from union_limits1 import merge
from itertools import chain

def bridge(op,l,h,a,b):
 return tuple(chain(*both(op,l,h,l,a,l,b)))

def fast(l,h,a,b,p,q):
 assert all(type(z)==int for z in (l,h,a,b,p,q)) and l<=a<h and l<=b<h
 return merge((c,d) for c,d in bridge(Ints,l,h,a,b) if c<=d and p==q)

def test():
 # Independent relational spec: a conflict is a pair of different active
 # classifications, each at least as high as every active classification.
 l,h,a,b,p,q,x='l h a b p q x'.split();names=[l,h,a,b,p,q,x]
 def And(*xs):return '(and '+' '.join(xs)+')'
 def Or(*xs):return '(or '+' '.join(xs)+')'
 def le(j,k):return f'(<= {j} {k})'
 def inside(c,d):return And(le(c,x),le(x,d))
 def spec(opened=False):
  rows=[]
  for i,(end,rank) in enumerate(((a,p),(b,q))):
   rows.extend([(inside(l,end),rank,0),(inside(f'(+ {end} {int(not opened or i==0)})',h),rank,1)])
  def wins(g,r):return And(g,*(f'(=> {o} {le(s,r)})' for o,s,_ in rows))
  return Or(*(And(wins(g,r),wins(o,s)) for g,r,v in rows for o,s,w in rows if v!=w))
 conflict=spec();mask=Or(*(inside(*c) for c in bridge(Terms,l,h,a,b)));computed=And('(= p q)',mask)
 def ne(u,v):return f'(distinct {u} {v})'
 steps=[('background','sat','true'),('all','unsat',ne(computed,conflict)),
        ('missing-priority','sat',And('(> p q)','(< a b)',ne(mask,conflict))),
        ('right-overlap','sat',And('(= p q)','(= a b)',ne(computed,spec(True)))),
        ('conflict','sat',And('(= p q)','(> a b)',conflict)),
        ('coincident','unsat',And('(= a b)',conflict))]
 lines=['(set-logic QF_LIA)']+[f'(declare-const {n} Int)' for n in names]+['(assert (and (<= l a) (< a h) (<= l b) (< b h)))']
 for _,expect,formula in steps:
  lines+=['(push 1)',f'(assert {formula})','(check-sat)']
  if expect=='sat':lines+=['(get-value ('+' '.join(names)+'))']
  lines+=['(pop 1)']
 return ('\n'.join(lines)+'\n').encode(),steps,names

def verify():
 import re
 b,steps,names=test();assert b==P('table.smt2').read_bytes(); h=sha256(b).hexdigest()
 out=P('table.out').read_bytes();assert P('cache').read_text().split()==['1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5',h,sha256(out).hexdigest()]
 lines=iter(out.decode().splitlines());r={}
 for k,s,_ in steps:
  assert next(lines)==s;r[k]=[s]
  if s=='unsat':continue
  data=' '.join(next(lines) for n in names).replace('(- ','-').replace(')','').replace('(','').split();assert data[::2]==names
  v=list(map(int,data[1::2]));l,u,a,b,p,q,x=v;r[k].append(v);assert l<=a<u and l<=b<u
  got=any(c<=x<=d for c,d in fast(*v[:-1]));base=l<=x<=u and (x<=a)!=(x<=b);assert got==(base and p==q)
  if k=='missing-priority':assert p>q and a<b and base and not got
  if k=='right-overlap':assert p==q and a==b==x and not got
  if k=='conflict':assert p==q and a>b and got
 assert next(lines,None) is None
 return r
if __name__=='__main__':
 import sys
 sys.stdout.buffer.write(test()[0])
