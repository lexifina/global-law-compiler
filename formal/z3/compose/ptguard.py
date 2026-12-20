"""Replay sparse core against the frozen SMT in a second parser.
No Z3, no calls to the reader or proof search. No legal claims; diagnostic only.
"""
import cvc5,json,hashlib,sys
from cvc5 import Kind as K
from functools import lru_cache
from math import prod
if not __debug__:raise SystemExit('Refusing optimized Python')

locks=['b4fe201cc5de910fb9ed692f78812f4bd59c31f2a611a80142874e5e1bddbc71',
       'b40639ba2f9793462af9ef521766e61b4fa7fc644cf2374cae67b1cdb802eeb2']
def frozen(i):
 b=open(['p.test','switch.json'][i],'rb').read()
 assert hashlib.sha256(b).hexdigest()==locks[i]
 return json.loads(b)

def match(x,r):
 p=r['projection'];c=p['steps']['core'];terms=c['terms']
 smt=p['header']+''.join('(assert '+p['assertions'][k]+')\n'for k in terms)
 assert hashlib.sha256(smt.encode()).hexdigest()==x['core']==c['sha256']
 tm=cvc5.TermManager();s=cvc5.Solver(tm);a=cvc5.InputParser(s)
 a.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,smt,'pt');sm=a.getSymbolManager()
 while not (cmd:=a.nextCommand()).isNull():assert not cmd.invoke(s,sm)
 names=[f'{t}_{i}'for t in ['principal','alternate']for i in range(len(r['rows']))]
 assert [str(x) for x in sm.getDeclaredTerms()]==names
 n=len(names);basis=range(n+1)
 # Determine a linear form from its values on 0,e1,...,en. No SMT solving.
 @lru_cache(None)
 def ev(t):
  k=t.getKind()
  if k==K.CONSTANT:
   i=names.index(str(t))+1;return [int(j==i) for j in basis]
  if k==K.CONST_INTEGER:return [int(str(t))]*(n+1)
  if k==K.MULT:assert sum(u.getKind()!=K.CONST_INTEGER for u in t)<=1
  else:assert k==K.ADD
  return list(map(prod if k==K.MULT else sum, zip(*map(ev,t))))
 labels=[];data=[]
 def visit(t):
  k=t.getKind()
  if k==K.AND:
   for u in t:visit(u)
  elif k==K.OR:
   z,=[u for u in t if str(u)!='false'];visit(z)
  else:
   left,right=map(ev,t)
   delta=[i-j for i,j in zip(left,right)]
   for sign in {K.LEQ:[1],K.GEQ:[-1],K.EQUAL:[1,-1]}[k]:
    c=delta[0];data.append([sign*c,[[i,sign*(d-c)]for i,d in enumerate(delta[1:]) if d!=c]])
    labels.append(tag)
 for tag,row in zip(terms,s.getAssertions(),strict=True):visit(row)
 ev.cache_clear();assert labels==x['labels'] and data==x['inputs']

def originals():return frozen(0),frozen(1)[1]
if __name__=='__main__':
 xs=[json.loads(s)for s in sys.stdin]
 for x,r in zip(xs,originals(),strict=True):match(x,r)
 for x in xs:print(json.dumps(x,separators=(',',':')))
