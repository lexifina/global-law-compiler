"""Closed integer intervals, software only.
Output two ordered lists of disjoint nonempty runs, left only and right only.
The same straight-line program emits SMT terms and computes on integers.
"""
import json,sys,hashlib
from pathlib import Path
H=lambda data:hashlib.sha256(data).hexdigest()
class Ints:
 lo=staticmethod(min); hi=staticmethod(max)
 pred=staticmethod(lambda x:x-1); succ=staticmethod(lambda x:x+1)
class Terms:
 lo=staticmethod(lambda x,y:f'(ite (< {x} {y}) {x} {y})')
 hi=staticmethod(lambda x,y:f'(ite (> {x} {y}) {x} {y})')
 pred=staticmethod(lambda x:f'(- {x} 1)'); succ=staticmethod(lambda x:f'(+ {x} 1)')

def subtract(op,l,h,a,b,c,d):
 start=op.hi(l,a); end=op.lo(h,b)
 return ((start,op.lo(end,op.pred(c))),(op.hi(start,op.succ(d)),end))

def both(op,l,h,a,b,c,d):
 return subtract(op,l,h,a,b,c,d),subtract(op,l,h,c,d,a,b)

def run(l,h,a,b,c,d):
 if any(type(x)!=int for x in (l,h,a,b,c,d)) or l>h or a>b or c>d:raise ValueError
 return tuple(tuple((u,v) for u,v in cells if u<=v) for cells in both(Ints,l,h,a,b,c,d))

def verify(reverse=False):
 names='l h a b c d x'.split() if not reverse else 'p q i j u v t'.split()
 l,h,a,b,c,d,x=names
 def seq(parts):return list(reversed(parts)) if reverse else list(parts)
 def conj(*atoms):return '(and '+' '.join(seq(atoms))+')'
 def disj(*atoms):return '(or '+' '.join(seq(atoms))+')'
 def mem(z,s,e):return conj(f'(<= {s} {z})',f'(<= {z} {e})')
 def nonempty(cells):return disj(*(f'(<= {s} {e})' for s,e in cells))
 def contains(cells):return disj(*(mem(x,s,e) for s,e in cells))
 def ne(g,h):return f'(distinct {g} {h})'
 lr,rl=both(Terms,l,h,a,b,c,d)
 dom=mem(x,l,h);left=mem(x,a,b);right=mem(x,c,d)
 direct=conj(dom,f'(xor {left} {right})')
 membership=disj(contains(lr),contains(rl)); existence=disj(nonempty(lr),nonempty(rl))
 # Independent piecewise existence test on clipped intervals, including two empty clips.
 s=f'(ite (> {a} {l}) {a} {l})'; e=f'(ite (< {b} {h}) {b} {h})'
 t=f'(ite (> {c} {l}) {c} {l})'; f=f'(ite (< {d} {h}) {d} {h})'
 ok=f'(<= {s} {e})'; ok2=f'(<= {t} {f})'
 clip=disj(ne(ok,ok2),conj(ok,ok2,disj(ne(s,t),ne(e,f))))
 single=conj(f'(= {a} {b})',f'(= {c} {d})',mem(a,l,h),mem(c,l,h))
 # Move upper edge of right interval to open.
 bad=disj(*(contains(z) for z in both(Terms,l,h,a,b,c,f'(- {d} 1)')))
 # A non-singleton, well formed even after the planted error; a clean control with the same inputs.
 profile=conj(f'(< {c} {d})',mem(d,l,h),f'(= {x} {d})')
 # Disjoint, ordered and complete even when a clip vanishes. For every nonempty cell,
 # querying its first integer witnesses the requested direction (pointwise theorem).
 cases=[('background','sat','true'),('A only','unsat',ne(contains(lr),conj(dom,left,f'(not {right})'))),
  ('B only','unsat',ne(contains(rl),conj(dom,right,f'(not {left})'))),
  ('exclusive','unsat',ne(membership,direct)),('exists','unsat',ne(existence,clip)),
  ('singleton','unsat',conj(single,ne(existence,ne(a,c)))),
  ('clean','unsat',conj(profile,ne(membership,direct))),('open right','sat',conj(profile,ne(bad,direct))),
  ('lost direction','sat',conj(single,ne(a,c),f'(= {x} {c})',ne(contains(lr),direct)))]
 body=['(set-logic QF_LIA)']+['(declare-const '+n+' Int)' for n in seq(names)]
 body+=['(assert '+p+')' for p in seq([f'(<= {l} {h})',f'(<= {a} {b})',f'(<= {c} {d})'])]
 tests=[]
 for label,pred,expr in seq(cases):
  tests.append([label,pred]);body+=['(push 1)','(assert '+expr+')','(check-sat)']
  if pred=='sat':body+=['(get-value ('+' '.join(names)+'))']
  body+=['(pop 1)']
 return ('\n'.join(body)+'\n').encode(),tests,names

def parse(raw,reverse=False):
 import re
 smt,tests,names=verify(reverse); lines=iter(raw.decode('ascii').splitlines());out={}
 for label,pred in tests:
  ans=next(lines);assert ans==pred,(label,ans,pred);w=None
  if ans=='sat':
   model=next(lines)
   while model.count('(')!=model.count(')'):model+=' '+next(lines)
   pairs=re.findall(r'\((\w+) (-?\d+)\)',re.sub(r'\(- (\d+)\)',r'-\1',model))
   assert [x for x,y in pairs]==names
   w=[int(y) for x,y in pairs];l,h,a,b,c,d,x=w
   result=run(*w[:-1]); truth=l<=x<=h and ((a<=x<=b)!=(c<=x<=d))
   yes=lambda z:any(u<=x<=v for cells in z for u,v in cells)
   assert yes(result)==truth
   if label=='open right':assert c<d and x==d and l<=d<=h and yes(run(l,h,a,b,c,d-1))!=truth
   if label=='lost direction':assert a==b!=c==d==x and l<=a<=h and truth and not yes(result[:1])
  out[label]=[ans,w]
 assert next(lines,None)==None
 return out
if __name__=='__main__':
 assert __debug__ and sys.argv[1] in ['0','1']
 sys.stdout.buffer.write(verify(sys.argv[1]=='1')[0])
