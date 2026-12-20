"""arbitrary finite sets, no text semantics.
Two tests s,e; each cell records A,B membership. x and y distinct.
"""
from share_window1 import Cache
from itertools import product
pairs='se'; strata='xyr'; cells=('00','01','10','11')
V=['n']+[p+t+c for p,t,c in product(pairs,strata,cells)]
def total(seq):return '(+ '+' '.join(seq)+')'
def allof(seq):return '(and '+' '.join(seq)+')'
def equal(a,b):return f'(= {a} {b})'
def neg(a):return f'(not {a})'
def axioms():
 return ['(>= n 0)']+[f'(>= {v} 0)' for v in V[1:]]+[
    equal(total(p+t+c for c in cells),('n' if t=='r' else '1')) for p,t in product(pairs,strata)]

def observations():
 # Order of s and e normalized. Signed difference means exclusive membership.
 def diff(p):return allof(equal(p+t+c,int(p+t+c in ('sx10','sy01'))) for t,c in product(strata,('01','10')))
 return [diff('s'),diff('e'),equal(total(p+t+c for p,t,c in product(pairs,strata,('10','11'))),2),equal('(+ ex10 ex11)',1)]

def reference():
 # Direct per-input identity: all and only required cells filled.
 return allof(equal(p+t+c, ('n' if t=='r' else 1) if c==required else 0)
   for p,t,required in [('s','x','10'),('s','y','01'),('s','r','00'),('e','x','11'),('e','y','00'),('e','r','00')]
   for c in cells)

def program():
 db=Cache();obs=observations();target=reference();sig=allof(obs)
 # Use the same summed sizes as the rival program, including the second inputs.
 sizes=allof(equal(total(p+t+c for t,c in product(strata,cells) if c[j]=='1'),1) for p,j in product(pairs,range(2)))
 tests=[('background',[],'sat'),('clean exists',[target,sig],'sat'),('miss',[sig,neg(target)],'unsat'),
   ('false alarm',[target,neg(sig)],'unsat'),('four sizes miss',obs[:2]+[sizes,neg(target)],'sat')]
 # Minimality and mutants: remove one observation; require a real change.
 for j,k in enumerate(('split','equal','mass','anchor')):
  tests.append(('omit '+k,obs[:j]+obs[j+1:]+[neg(target)],'sat'))
 # Nontrivial strengthening: total size at most two suffices; check the extra slack cannot fire.
 cap=obs[2].replace('(= ','(<= ',1)
 tests += [('slack',[obs[0],obs[3],cap,neg(obs[2])],'unsat'),
           ('one more admits change',[obs[0],obs[1],obs[3],cap.replace(' 2)',' 3)'),neg(target)],'sat')]
 db.section('paired subset identity','Int',V,axioms(),tests)
 return db
