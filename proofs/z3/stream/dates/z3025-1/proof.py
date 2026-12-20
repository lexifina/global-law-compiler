# proof-id: pf-1265045ee976
"""Run beside verify.py and evidence.txt with python proof.py SEED.

Conditional on all non-duration conditions, an actual subsidised place used on the
written part-time terms, and no split agreement. Single week repeated unchanged.
"""
import sys,re,z3,cvc5,datetime
from verify import provisions
seed=int(sys.argv[1]); assert z3.get_version_string()=='4.15.4' and cvc5.__version__=='1.3.1'
print(datetime.datetime.now(datetime.timezone.utc),seed,z3.get_version_string(),cvc5.__version__)
child,schedule,deleg,register,fees=[p['quoted'] for p in provisions]
assert 'bare delvis gjør bruk av barnehageplass' in child
assert 'avtalt ukentlig oppholdstid i barnehagen' in register
assert 'avtalt ukentlig oppholdstid under 41 timer' in fees
assert 'det er skriftlig avtalt redusert oppholdstid, ytes delvis kontantstøtte som følger:' in schedule
assert 'ikke gjør bruk av barnehageplass' in schedule and 'avtale om deling' in schedule
assert [p['sha256'] for p in provisions][1]=='5f750b5454e2b788a3e18fe55e04745204c090eb51df010aa3453be381066e96'
# Parse inclusive hour limits and percentage from each entire letter.
r=re.compile(r'^([a-d])\) med (\d+) prosent av full kontantstøtte når det er avtalt oppholdstid (?:fra og med (\d+) )?til og med (\d+) timer per uke\.?$',re.M)
bands=[(name,int(rate),60*int(lo or 0),60*int(hi)) for name,rate,lo,hi in r.findall(schedule)]
assert [b[0] for b in bands]==list('abcd')
zero=60*int(re.search(r'Det ytes ikke kontantstøtte hvis det er avtalt oppholdstid på (\d+) timer eller mer',schedule)[1])
print('minutes',bands,'zero from',zero)
t,p=z3.Ints('weekly_minutes percent')
domain=z3.And(t>0,t<=bands[1][3])
def assign(delete=False):
 # Full for non-use and zero included as alternatives, not silently omitted.
 return z3.Or(z3.And(t==0,p==100),z3.And(t>=zero,p==0),
   *[z3.And(True if delete and n=='b' else t>=lo,t<=hi,p==rate) for n,rate,lo,hi in bands])
def missing(delete=False):
 # Eliminate p by enumerating ALL outputs that occur in assign.
 return z3.And(domain,z3.Not(z3.Or(*[z3.substitute(assign(delete),(p,z3.IntVal(v))) for v in [0,100]+[b[1] for b in bands]])))
def check(label,formula,expect):
 s=z3.Solver();s.set(timeout=4000,random_seed=seed);s.add(formula)
 res=str(s.check()); assert res==expect,(label,res)
 c=cvc5.Solver();c.setOption('tlimit-per','4000');c.setOption('seed',str(seed))
 ip=cvc5.InputParser(c);ip.setStringInput(cvc5.InputLanguage.SMT_LIB_2_6,'(set-logic QF_LIA)\n'+s.to_smt2(),label)
 while True:
  cmd=ip.nextCommand()
  if cmd.isNull():break
  reply=cmd.invoke(c,ip.getSymbolManager()).strip()
  if cmd.getCommandName()=='check-sat':other=reply
  else:assert not reply,reply
 assert other==res;print(label,res,other)
check('gap',missing(),'sat')
check('510-no-output',z3.And(domain,t==510,assign()),'unsat')
check('510-in-gap',z3.And(missing(),t==510),'sat')
check('exact-gap-xor',z3.Xor(missing(),z3.And(480<t,t<540)),'unsat')
for m,v in [(480,80),(540,60)]:check(str(m),z3.And(domain,t==m,assign(),p==v),'sat')
check('whole-hour-gap',z3.And(missing(),t%60==0),'unsat')
check('delete-b-floor-gap',missing(True),'unsat')
check('delete-b-floor-510',z3.And(domain,t==510,p==60,assign(True)),'sat')
