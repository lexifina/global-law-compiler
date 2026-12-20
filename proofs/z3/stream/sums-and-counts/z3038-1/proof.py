# proof-id: pf-57d36d3912f9
"""HR EP 2024, list allocation only. See prereg/1.md, quotes in p.json in order."""
import sys,json,hashlib,math
from pathlib import Path
P=Path(__file__).resolve().parent
quotes=json.loads((P/'p.json').read_bytes()); assert len(quotes)==8
for p in quotes:
 assert hashlib.sha256(p['quoted'].encode()).hexdigest()==p['sha256']
 assert p['quoted'] in (P/'prereg/1.md').read_text()
engine,seed=sys.argv[1:];seed=int(seed)
if engine=='z3':
 import z3 as z
 z.set_param('smt.random_seed',seed)
else:
 assert engine=='cvc5'
 import cvc5.pythonic as z
print(engine,seed)
def check(label,want,*constraints):
 s=z.Solver();s.add(*constraints);r=str(s.check());print(label,r);assert r==want
 if want=='sat':return s.model()
# Quotes 1,2,6: one district, one valid list vote each, actual 25 lists.
# 750000 hypothetical voters of 3524179 enrolled (1275 I); no preferences.
# Quote 3: inclusive threshold; quote 7 confirms application by commission.
T=750000;N=25;K=12 # quote 5
v=[z.Int('v%d'%i) for i in range(N)]
def gate(x,total):return 100*x>=5*total
# Control: all-valid dispersal cannot exhaust the gate with <=20 lists
# (pad with zeros). Symbolic positive total.
t=z.Int('t')
check('up_to_20','unsat',t>0,sum(v[:20])==t,*[z.And(x>=0,z.Not(gate(x,t))) for x in v[:20]])
# Search a strict order with equal steps to isolate threshold from ties.
m=check('field','sat',sum(v)==T,*[x>0 for x in v],*[v[i]==v[i+1]+1 for i in range(N-1)])
w=[m.eval(x).as_long() for x in v];print(w);assert sum(w)==T
# Even granting arbitrary ranking, no complete award on this field.
a=[z.Int('a%d'%i) for i in range(N)]
check('relaxed','unsat',sum(a)==K,*[z.And(x>=0,z.Implies(x>0,gate(y,T))) for x,y in zip(a,w)])
# Quote 4: exact quotient order. Pick an integer scaled cutoff, count
# every qualifying quotient >= cutoff. No cutoff tie in the mutation.
scale=math.lcm(*range(1,K+1));cut=z.Int('cut')
for active in (True,False):
 rules=[cut>0,sum(a)==K]
 for x,y in zip(a,w):
  eligible=gate(y,T) if active else True
  rules.append(x==sum(z.If(z.And(eligible,cut<=y*(scale//d)),1,0) for d in range(1,K+1)))
 if active:check('statute','unsat',*rules)
 else:
  m=check('delete_25','sat',*rules)
  result=[m.eval(x).as_long() for x in a];print(result)
  assert result==[1]*K+[0]*(N-K) and 2*w[K-1]>max(w) and w[K-1]>w[K]
print('PASS')
