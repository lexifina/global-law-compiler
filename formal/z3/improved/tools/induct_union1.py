"""proofimp-z3-20261217-0345
Pointwise finite-list induction checks for the integer union software only.
SMT-LIB emitted once; each distinct obligation has its own receipt key.
"""
import re, sys, json, hashlib, inspect, ast
from pathlib import Path as P
assert __debug__
sys.path.insert(0,str(P(__file__).resolve().parent))
import union_limits1 as U
from limits1 import Terms, H, verify, parse
pairs=['a','b','c','d','l','h','x']; flags=['p','q','r','s','either']
def link():
 # Demand the exact source shape whose loops and branches are expanded here.
 expected='''
def merge(seq):
 out=[]
 for a,b in sorted(seq):
  assert type(a)==type(b)==int and a<=b
  if out and out[-1][1]>=a-1:out[-1]=(out[-1][0],max(b,out[-1][1]))
  else:out.append((a,b))
 return tuple(out)
def difference(l,h,A,B):
 todo=merge((max(a,l),min(b,h)) for a,b in merge(A) if b>=l and a<=h)
 for u,v in merge(B):
  todo=tuple(cell for a,b in todo for cell in run(l,h,a,b,u,v)[0])
 return todo
@lru_cache(None)
def compute(l,h,mode,A,B):
 assert type(l)==type(h)==int and l<=h and mode in ('either','a_only')
 return merge(difference(l,h,A,B)+(difference(l,h,B,A) if mode=='either' else ()))
'''
 tree=lambda x:ast.dump(ast.parse(x))
 assert tree(expected)==tree(''.join(inspect.getsource(f) for f in [U.merge,U.difference,U.compute]))
 # Consume, never re-solve, the cached theorem for one subtraction cell.
 streams=json.loads(P('../solver-cache.json').read_bytes())
 for k,stream in enumerate(streams):
  smt,tests,names=verify(bool(k)); raw=P(f'../{k}.out').read_bytes()
  assert H(smt)==stream['stream'] and H(raw)==stream['receipt']
  assert parse(raw,bool(k))==stream['answers'] and stream['answers']['A only']==['unsat',None]
 assert len(streams)==2

def expr(op,*args):return '('+' '.join([op,*args])+')'
def mem(a,b):return f'(and (<= {a} x) (<= x {b}))'
def ne(a,b):return expr('distinct',a,b)
def dis(a,b):return expr('or',a,b)
def con(a,b):return expr('and',a,b)
def diff(a,b):return con(a,expr('not',b))
def choose(cond,y,n):return expr('ite',cond,y,n)
def cases():
 # p: membership in earlier output; [a,b] last cell; [c,d] incoming.
 A=mem('a','b'); C=mem('c','d'); box=mem('l','h')
 separate=dis(A,C); coalesce=mem('a',Terms.hi('d','b'))
 def merge(test):return dis('p',choose(test,coalesce,separate))
 mismatch=lambda guard:ne(merge(guard),dis('p',separate))
 sort='(<= a c)'; touch='(>= b (- c 1))'
 yield 'background','sat','true'
 yield 'merge-step','unsat',con(sort,mismatch(touch))
 yield 'drop-sort','sat',mismatch(touch)
 yield 'bridge-one-hole','sat',con(sort,mismatch('(>= b (- c 2))'))
 yield 'range-advance','unsat','(and (not (>= b (- c 1))) (>= (+ b 1) c))'
 yield 'valid-join','unsat',con('(<= a b)',f'(> a {Terms.hi("d","b")})')
 yield 'unordered-first','sat',f'(> a {Terms.hi("d","b")})'
 # Clipping guard and clipped membership. No nonempty premise for either interval here.
 guard='(and (>= b l) (<= a h))';clipped=mem(Terms.hi('a','l'),Terms.lo('b','h'))
 def clip(g):return ne(con(g,clipped),con(A,box))
 yield 'clip','unsat',clip(guard)
 yield 'exclude-lower-contact','sat',clip('(and (> b l) (<= a h))')
 yield 'clip-ordered','unsat',f'(and (<= a b) (<= l h) {guard} (> {Terms.hi("a","l")} {Terms.lo("b","h")}))'
 # Empties, pointwise homomorphisms for appending a cell, outer fold, final branch.
 # p=A, q=already removed, r=next cell, s=box (arbitrary membership bits).
 yield 'empty-and-initial','unsat','(or (or false false) (distinct (and false s) false) (distinct (and false (not q)) false) (distinct (and (and p s) (not false)) (and p s)))'
 yield 'clip-append','unsat',ne(dis(con('p','s'),con('q','s')),con(dis('p','q'),'s'))
 sub=lambda z:diff(con(z,'s'),'r')
 yield 'inner-append','unsat',ne(dis(sub('p'),sub('q')),sub(dis('p','q')))
 state=diff(con('p','s'),'q'); result=diff(con('p','s'),dis('q','r'))
 yield 'outer-append','unsat',ne(sub(state),result)
 yield 'restart-left','sat',ne(sub('p'),result)
 rev=diff(con('q','s'),'p')
 spec=con('s',choose('either',ne('p','q'),diff('p','q')))
 yield 'select-mode','unsat',ne(dis(state,choose('either',rev,'false')),spec)
 yield 'force-symmetric','sat',ne(dis(state,rev),spec)
 # From a pointwise theorem to a decision by nonempty list of ordered output intervals.
 yield 'first-start','unsat',f'(and (<= a b) (= x a) (not {A}))'
 # Every emitted endpoint contributes a start and an after-end event.
 def active(end):return f'(- (ite (<= a x) 1 0) (ite (<= {end} x) 1 0))'
 def counts(end):return ne(active(end),choose(A,'1','0'))
 yield 'event-indicator','unsat',con('(<= a b)',counts('(+ b 1)'))
 yield 'drop-order','sat',counts('(+ b 1)')
 yield 'early-end','sat',con('(<= a b)',counts('b'))
 yield 'event-union','unsat',con('(and (>= c 0) (>= d 0))',ne('(> (+ c d) 0)','(or (> c 0) (> d 0))'))
 # a is the preceding inspected coordinate, x any later uninspected coordinate. c,d are cell endpoints.
 yield 'event-gap','unsat',f'(and (<= a x) (not (and (< a c) (<= c x))) (not (and (< a (+ d 1)) (<= (+ d 1) x))) (distinct (and (<= c a) (<= a d)) {C}))'
 yield 'drop-nonnegative','sat',ne('(> (+ c d) 0)','(or (> c 0) (> d 0))')
 # Decode sweep counter flags: 1=B only, 2=A only.
 bits='(+ (ite p 2 0) (ite q 1 0))'
 yield 'event-code','unsat',ne(f'(or (= {bits} 2) (and either (= {bits} 1)))',choose('either',ne('p','q'),diff('p','q')))

def checks():
 link()
 head=['(set-logic QF_LIA)']+[f'(declare-const {v} Int)' for v in pairs]+[f'(declare-const {v} Bool)' for v in flags]
 stream=head[:];index={};content=set()
 for label,want,formula in cases():
  # Normal form for this fixed grammar: canonical declarations, single spacing, one assertion.
  assertion='(assert '+' '.join(formula.split())+')'
  key=H(('\n'.join(head+[assertion])+'\n').encode());assert key not in content and label not in index
  content.add(key);index[label]=[want,key]
  stream+=['(push 1)',assertion,'(check-sat)']
  if want=='sat':stream+=['(get-value ('+' '.join(pairs+flags)+'))']
  stream+=['(pop 1)']
 return ('\n'.join(stream)+'\n').encode(),index

def replay(label,row):
 a,b,c,d,l,h,x=map(row.get,pairs);p,q,r,s,either=map(row.get,flags)
 if label=='background':return True
 if label in ['drop-sort','bridge-one-hole']:
  left=a<=x<=b;right=c<=x<=d
  if label=='drop-sort': assert a>c and b>=c-1
  else: assert a<=c and b==c-2
  return (p or a<=x<=max(b,d))!=(p or left or right)
 if label=='unordered-first':return a>max(b,d)
 if label=='exclude-lower-contact':return x==b==l and a<=x<=h
 if label=='restart-left':return p and s and q and not r
 if label=='force-symmetric':return not either and not p and q and s
 if label=='drop-order':return b<x<a
 if label=='early-end':return a<=b==x
 if label=='drop-nonnegative':return max(c,d)>0 and c+d<=0
 raise AssertionError(label)

def receive(data,index):
 out={};lines=iter(data.decode('ascii').splitlines())
 for label,(expected,key) in index.items():
  ans=next(lines);assert ans==expected,(label,ans,expected)
  vals={}
  if ans=='sat':
   body=next(lines)
   while body.count('(')!=body.count(')'):body+=' '+next(lines)
   vals0=re.findall(r'\((\w+)\s+(-?\d+|true|false)\)',re.sub(r'\(- (\d+)\)',r'-\1',body))
   assert [k for k,v in vals0]==pairs+flags
   vals={k:int(v) if k in pairs else v=='true' for k,v in vals0}
   assert replay(label,vals),label
  out[key]=dict(label=label,answer=ans,values=vals)
 assert next(lines,None) is None
 return out

def emit(path,data,stage):
 f=P(path)
 if not f.exists():
  assert stage
  with f.open('xb') as w:w.write(data)
 assert f.read_bytes()==data

def main(mode):
 assert mode in ['prepare','receive','check']
 smt,index=checks();enc=lambda v:(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()
 emit('queries.smt2',smt,mode=='prepare');emit('expectations.json',enc(index),mode=='prepare')
 print(len(index),'unique obligations',H(smt))
 if mode=='prepare':return
 raw=P('answers.out').read_bytes();result=receive(raw,index)
 emit('cache.json',enc(dict(stream=H(smt),receipt=H(raw),answers=result)),mode=='receive')
 print(sum(a['answer']=='unsat' for a in result.values()),'UNSAT;',sum(a['answer']=='sat' for a in result.values()),'SAT replayed')
if __name__=='__main__':main(sys.argv[1])
