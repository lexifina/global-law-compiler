"""Synthetic held-pattern stress tests, NOT taken from any review sets."""
from pathlib import Path as P
import hashlib,re,json,sys,collections
D=P('compose');sys.path.insert(0,str(D));from run import solve
h=lambda s:hashlib.sha256(s.encode()).hexdigest()
files={f.name:h(f.read_text())for f in D.glob('*.py')if f.stem in sys.modules or f.stem in ("agecase","scope","prose")}
s='In this Act— “minor” means a person who has not attained the age of 18 years;'
t='24. (1) Nothing in this section shall apply in relation to any male minor under the age of 20 years or to any female minor under the age of 17 years. (2) It shall be lawful for a minor upon or in contemplation of his or her marriage, with the sanction of the Supreme Court, to make a valid and binding settlement or contract for the settlement of all or any part of his or her property, or property over which he or she has any power of appointment, whether real or personal, or whether in possession, reversion, remainder, or expectancy; and any conveyance, appointment or assignment of any such real or personal property or contract to make a conveyance, appointment, or assignment thereof, executed by a minor, in the circumstances aforesaid and with the sanction of the Supreme Court, for the purpose of giving effect to such a settlement shall be as valid and effectual as if the minor were a person of full age: Provided that— (a) subsection (2) shall not extend to powers as to which it is expressly declared that they shall not be exercised by a minor; and (b) where any appointment under a power of appointment, or any disentailing assurance, has been executed by a minor tenant in tail under this section and the person executing the appointment or assurance subsequently dies while he or she is still a minor, then the appointment or disentailing assurance shall become absolutely void.'
cases=[]
def check(k,a=s,b=t,extra=None,want=None):
 p,r,box,c=solve(dict(lang='en',pp=[dict(prov_id=str(i),text=u)for i,u in enumerate([a,b]+([extra]if extra else []))]));assert box['result']=='sat'
 qs=[z for z in r if z['question'].kind.startswith('capacity:')];ans={}
 for z in qs:
  assert z['verdict']=='UNKNOWN' and not z['hit']
  if z['signal']:assert z['cvc5']['positive']=='unsat'
  ans[z['question'].kind[9:]]=dict(signal=z['signal'],val=z['positive']['result'],core=z['positive'].get('core'),reason=z['reason'],controls={l:m['result']for l,m in z.items()if l.startswith(('live','without'))})
 cases.append(dict(k=k,a=a,b=b,extra=extra,ans=ans,want=want))
for i in range(15,22):
 for j in range(15,22):
  f=36-j;check('cuts',s.replace('18',str(i)),t.replace('20','J').replace('17',str(f)).replace('J',str(j)),want={k:'sat'if n<i else 'unsat'for k,n in [('male',j),('female',f)]})
bad=[c for c in cases if {k:m['val']for k,m in c['ans'].items()}!=c['want']];print(len(cases),'grid mismatches',len(bad),cases[23]['ans']);assert not bad
for u in (' This definition does not apply to section 24.',' except for married persons.',' Section 24 shall apply as if “minor” meant a person under the age of 25 years.',' A person aged over sixteen is of full age for the purposes of section 24.',' provided that in section 24 the age shall be twenty-one years.'):
 check('tail',s+u);check('extra',extra=u)
for k,u in [('court','of the Supreme Court,'),('def','means a person'),('restrict','subsection (2) shall')]:
 for v in {'court':['of the HighCourt,','of the SupremeCourt,','of the Constitution Court,'],'def':['means a person under the age of sixteen or a person','means a person save in section 24 who','means an individual'], 'restrict':['subsection (1) shall','subsection (2) alone shall','subsection (2) shall never']}[k]:check(k,s.replace(u,v),t.replace(u,v,1))
check('courtSuffix',b=t.replace('of the Supreme Court,','of the OtherSupreme Court,',1))
print(len(cases)-49,'structural signals in',collections.Counter(c['k']for c in cases[49:]if any(r['signal']for r in c['ans'].values())))
P(__file__).with_suffix('').with_suffix('.json').write_text(json.dumps(dict(files=files,cases=cases)))
