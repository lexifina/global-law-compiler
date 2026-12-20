"""20261217-1800
Diagnostic over abstract ticks. No reading of legal time or rounding inferred.
"""
from inputs import *
from share_window1 import Cache,wire
from attack import terms,Q

def settings():
 ref=R.parent/'formal-wave/wlform-nation/ev/timecase.py'
 assert H(ref.read_bytes())=='c2a99c6ddd269503d8e2e1b911783d80ca00120285911ea57c4d58453789e26d'
 assert 'for request in range(60*n+k)for delay in range(24*60+1) if request+delay>72*60+1' in ref.read_text()
 for j in range(2):
  i='nation:N6:N6'+str(j)+':0';A,D=terms(i);o,_,c=A[1];s=int(o=='<')
  assert D==dict.fromkeys('rax','Real') and s==1-j and c==[72,48][j]
  assert A==(('<=',0,'r'),(['<','<='][j],'r',c),('<=','r','a'),('<=','a',('+','r',24)),('<=','x',('+',72,('*',7,24))),('<',72,'x'),('<','x','a'))
  yield i,int(c*60),s,24*60,72*60,(72+7*24)*60

def no(p):return '(not '+p+')'
def both(ps):return '(and '+' '.join(ps)+')'
def facts(c,s,d,b,h):
 real=(c>=s and h>b and c+d>b);grid=(c>=s and h>b and c-s+d>=b+2)
 return real,grid

def rule(r='r',a='a',x='x'):
 return both([f'(>= {r} 0)',f'(ite (= s 1) (< {r} c) (<= {r} c))',f'(<= {r} {a})',f'(<= {a} (+ {r} d))',f'(< b {x})',f'(<= {x} h)',f'(< {x} {a})'])

def general(db):
 base=['(>= c 0)','(>= d 0)','(>= b 0)','(>= h b)','(or (= s 0) (= s 1))']
 pre=['(>= c s)','(> h b)'];r=pre+['(> (+ c d) b)'];g=pre+['(>= (+ (- c s) d) (+ b 2))']
 for typ,conditions,offset,x in [('Real',r,'(/ s 4.0)','(+ b 0.5)'),('Int',g,'s','(+ b 1)')]:
  box=base
  # For dense witnesses use unit slack only for construction; separate Int implication below.
  relaxed=both(['(or (= s 0) (> c 0))',*r[1:]])
  slack=both(['(>= c s)','(>= h (+ b 1))','(>= (+ c d) (+ b 1))'])
  f=both(conditions);req=f'(- c {offset})';w=rule(req,'(+ '+req+' d)',x)
  tests=[('background',[],'sat'),('attained',[rule()],'sat'),('necessary',[rule(),no(relaxed if typ=="Real" else f)],'unsat'),('sufficient',[slack if typ=="Real" else f,no(w)],'unsat')]
  for k,x0 in enumerate(conditions):
   tests.append(('drop condition '+str(k),[no(x0),*conditions[:k],*conditions[k+1:]],'sat'))
  db.section('all '+typ,typ,'csdbhrax',box,tests)
 R,G=both(r),both(g);diff=both([R,no(G)])
 band=both(pre+['(>= (+ c d) (+ b 1))','(<= (+ c d) (+ b 1 s))'])
 tests=[('integer bridge necessary',[relaxed,no(R)],'unsat'),('integer bridge sufficient',[R,no(slack)],'unsat'),('exact band',[f'(xor {band} {diff})'],'unsat'),('no opposite error',[G,no(R)],'unsat'),('closed gap',[diff,'(= s 0)'],'sat'),('open gap',[diff,'(= s 1)'],'sat')]
 out={}
 for i,c,s,d,b,h in settings():
  fixed=[f'(= {v} {y})' for v,y in zip('sdbh',[s,d,b,h])];orig=f'(= c {c})'
  a,t=facts(c,s,d,b,h);assert a==t==bool(s)
  tests.extend([(i+' original '+label,fixed+[orig,y],'sat' if a else 'unsat')for label,y in [('continuous',R),('grid',G)]])
  # plain enumeration on the cutoff axis; solver proves global minimality
  n,k=next((n,k) for n in range(c+b+3) for k in [c-n,c+n] if k>=0 and facts(k,s,d,b,h)==(True,False))
  tests.extend([(i+' closer',fixed+[diff,f'(> c {c-n})',f'(< c {c+n})'],'unsat'),(i+' at minimum',fixed+[diff,f'(= c {k})'],'sat')])
  r0=Q(k)-Q(s,4);x0=Q(b)+Q(1,2);a0=r0+d
  assert 0<=r0<=k and (not s or r0<k) and b<x0<=h and x0<a0 and k-s+d<=b+1
  out[i]=dict(ticks_per_hour=60,original=c,strict=bool(s),both_before=a,delay=d,boundary=b,horizon=h,nearest_cut=k,distance=n,
   replay=f'Changing just the cutoff from {c} to {k} minutes, request at {float(r0)}, decide at {float(a0)}; at {float(x0)} the boundary has passed and decision is pending. On whole minutes even the latest decision ({k-s+d}) is no later than the first minute after the boundary ({b+1}).')
 db.section('comparison','Int','csdbh',base,tests)
 return out

def generate():
 db=Cache();out=general(db)
 return {'grid.smt2':db.data.encode(),'grid.out':db.answers(),'grid.json':wire(dict(questions=db.db,replay=out)) + b'\n'}
if __name__=='__main__':
 data=generate();sys.stdout.buffer.write(data['grid.smt2'])
