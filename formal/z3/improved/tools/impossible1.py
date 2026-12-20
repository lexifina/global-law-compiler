"""Plain closed integer intersection; no law inputs in generic SMT tests."""
from limits1 import Ints,Terms,H
import sys
assert __debug__
Z3='1bfaf5bbe81fd0b7800500ee08eef426aaabe18f8b9c4c4c32adffcd72f86cd5'
def clip(op,l,h,a,b,c,d):return op.hi(l,op.hi(a,c)),op.lo(h,op.lo(b,d))
def meet(l,h,a,b,c,d):
 if not all(type(x)==int for x in (l,h,a,b,c,d)) or l>h or a>b or c>d:raise ValueError
 s,e=clip(Ints,l,h,a,b,c,d)
 return (s,e) if s<=e else None

def verify(reverse):
 names=('i j u v p q y' if reverse else 'l h a b c d x').split();l,h,a,b,c,d,x=names
 def order(args):return list(reversed(args)) if reverse else args
 def both(*xs):return '(and '+' '.join(order(xs))+')'
 def le(a,b):return f'(<= {a} {b})'
 def inside(z,s,e):return both(le(s,z),le(z,e))
 def eligible(z):return both(inside(z,l,h),inside(z,a,b),inside(z,c,d))
 def diff(x,y):return f'(distinct {x} {y})'
 s,e=clip(Terms,*names[:-1]); exists=le(s,e);cond=inside(x,s,e)
 # Independent existence comparator: 3 pairwise overlap checks for closed intervals.
 pairs=both(le(l,b),le(a,h),le(l,d),le(c,h),le(a,d),le(c,b))
 # A point outside the intersection exists in the box iff one endpoint is outside it.
 full=both(eligible(l),eligible(h)); missed=both(inside(x,l,h),f'(not {eligible(x)})')
 p=[('background','sat','true'),('point','unsat',diff(cond,eligible(x))),('existence','unsat',diff(exists,pairs)),
 ('minimum','unsat',both(exists,f'(not {eligible(s)})')),('maximum','unsat',both(exists,f'(not {eligible(e)})')),
 ('outside','unsat',both(full,missed)),('clean','unsat',both(f'(= {s} {e})',diff(exists,pairs))),
 ('strict','sat',both(f'(= {s} {e})',diff(f'(< {s} {e})',pairs))),('wrong-sign','sat',both(eligible(l),missed)),
 ('extension','sat',both(f'(< {s} {e})',eligible(x),f'(= {x} {e})'))]
 text=['(set-logic QF_LIA)']+['(declare-const '+n+' Int)' for n in order(names)]+[f'(assert {z})' for z in order([le(l,h),le(a,b),le(c,d)])]
 for k,v,z in order(p):
  text+=['(push 1)',f'(assert {z})','(check-sat)']
  if v=='sat':text+=['(get-value ('+' '.join(names)+'))']
  text+=['(pop 1)']
 return ('\n'.join(text)+'\n').encode(),[(k,v) for k,v,z in order(p)],names

def replay(k,out):
 import re
 _,tests,names=verify(k);lines=iter(out.decode('ascii').splitlines());results={}
 for label,pred in tests:
  status=next(lines);assert pred==status;desc=None
  if status=='sat':
   text=next(lines)
   while text.count('(')!=text.count(')'):text+=' '+next(lines)
   pairs=re.findall(r'\((\w+) (-?\d+)\)',re.sub(r'\(- (\d+)\)',r'-\1',text));assert [i for i,v in pairs]==names
   l,h,a,b,c,d,x=[int(v) for i,v in pairs];m=meet(l,h,a,b,c,d)
   inside=lambda y:l<=y<=h and a<=y<=b and c<=y<=d
   desc=f'Box [{l},{h}], restrictions [{a},{b}] and [{c},{d}]. '
   if label=='strict':
    assert m and m[0]==m[1] and inside(m[0]);desc+=f'Only {m[0]} works. A strict overlap comparison rejects it.'
   elif label=='wrong-sign':
    assert inside(l) and l<=x<=h and not inside(x);desc+=f'{x} fails a restriction but {l} meets both. One failure does not imply no successes.'
   elif label=='extension':
    assert m and m[0]<m[1]==x and inside(x);desc+=f'Dropping the last point {x} loses a solution while {m[0]} still works.'
   else:assert label=='background';desc+=f'{l} lies in the box; no further demand on the background.'
  results[label]=[status,desc]
 assert next(lines,None) is None
 return results
if __name__=='__main__':
 assert sys.argv[1] in ['0','1'];sys.stdout.buffer.write(verify(int(sys.argv[1]))[0])
