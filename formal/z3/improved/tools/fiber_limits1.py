"""proofimp-z3-20261217-1940.
Software identifiability of paired directed differences. No text inputs.
"""
from share_window1 import Cache,wire,H
from limits1 import Terms,both
from union_limits1 import difference,merge
from functools import lru_cache
assert __debug__

def theory():
 db=Cache()
 # First relation empty both ways (same clipped set), second split p:10 q:01.
 # Normalize by ordering the private marks, not by guessing which rule was edited.
 names='lhpqabcdx'; box=['(<= l a b h)','(<= l c d h)','(<= l p)','(< p q)','(<= q h)']
 U,V=both(Terms,*'lhabcd')
 def mem(x,pair):return f'(<= {pair[0]} {x} {pair[1]})'
 def has(x,cells):return '(or '+' '.join(mem(x,t) for t in cells)+')'
 def ok(x):return f'(and (= {has(x,U)} (= {x} p)) (= {has(x,V)} (= {x} q)))'
 single='(and (= a p) (= b p) (= c q) (= d q))'
 bridge='(and (= a p) (= b (- q 1)) (= c (+ p 1)) (= d q))'
 gap='(< (+ p 1) q)'; canonical=f'(or {single} {bridge})'
 no=lambda x:f'(not {x})'
 # Necessity proved by even these weak consequences of full equality.
 local=[ok(t) for t in ['a','b','c','d','p','q','(+ p 1)','(- q 1)']]
 tests=[('background',[],'sat'),('singles feasible',local+[single,gap],'sat'),
        ('bridge feasible',local+[bridge,gap],'sat'),('complete',local+[no(canonical)],'unsat'),
        ('sound',[canonical,no(ok('x'))],'unsat'),('adjacent',[canonical,no(gap),no(single)],'unsat'),
        ('fault singleton inference',local+[no(single)],'sat'),
        ('clean plus one absent',local+[gap,no(mem('(+ p 1)',('a','b'))),no(single)],'unsat'),
        ('misplaced absence',local+[gap,no(mem('q',('a','b'))),no(single)],'sat')]
 db.section('clipped intervals','Int',names,box,tests)
 # No connectedness restriction. Tied set R shared; M changes to N; P,Q are private bits.
 val=['(or (= '+s+' 0) (= '+s+' 1))' for s in 'rmnpq']+['(<= (+ p q) 1)']
 clean=['(not (and (= r 1) (= m 0)))','(not (and (= m 1) (= r 0)))']
 observed=['(= (= p 1) (and (= r 1) (= n 0)))','(= (= q 1) (and (= n 1) (= r 0)))']
 form='(ite (= (+ p q) 0) (= r m n) (and (= r p) (= m p) (= n q)))'
 db.section('sets','Int','rmnpq',val,[('invert',[f'(distinct (and {" ".join(clean+observed)}) {form})'],'unsat'),
   ('drop clean',observed+[no(form)],'sat'),('drop split',clean+[no(form)],'sat'),
   ('hidden bit',clean+observed+['(= p q 0)','(= r 1)'],'sat'),
   ('negative probe',clean+observed+['(= p q 0)','(= r 0)','(or (= m 1) (= n 1))'],'unsat')])
 return db

@lru_cache(None)
def alternatives(l,h,p,q):
 """Interval inverses (left-private p, right-private q); plus generic one-tick insertions."""
 assert all(type(v)==int for v in (l,h,p,q)) and l<=p<=h and l<=q<=h and p!=q
 pair=lambda common:tuple(merge(((v,v),*common)) for v in (p,q))
 a,b=sorted((p,q));base=pair(());options=[base];need=()
 if a+1<b:options.append(pair(((a+1,b-1),)));need=(a+1,)
 free=tuple(x for x in range(l,h+1) if x not in (p,q))
 for X,Y in options:
  assert difference(l,h,X,Y)==((p,p),) and difference(l,h,Y,X)==((q,q),)
 return tuple(options),need,free

def add(pair,x):return tuple(merge((*side,(x,x))) for side in pair)
