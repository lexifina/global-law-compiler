import fcntl,sys,os,json,time,hashlib
from pathlib import Path
import admit,newdet
from governor import governor as gov
J=Path('../scriptchecks/jk');assert gov.FLOOR==0.02
regs=[]
for name,sha in json.load(open(J/"manifest39.json")).items():assert hashlib.sha256((J/name).read_bytes()).hexdigest()==sha
for d,n,b,reason in [('jk-extent',23,23,'Korean amendment date field outside calendar range'),('jk-particle',3,3,'Korean repeated noun before case particle')]:
 f=J/f'nd-{d}-39.json';rows=json.load(open(f));assert len(rows)==n and not Path('inbox',f.name).exists()
 for x in rows:
  assert x['kind'] in admit.open_kinds and x['kind'] not in admit.blocked;newdet.check(x,d)
 m=dict(read=n,real=b,unclear=n-b,artefact=0,basis='held context only; selected pattern review, not official precision or reader confirmations')
 e=dict(kinds=[rows[0]['kind']],inbox='inbox/'+f.name,measure=None,intake_self_measure=m,fixtures='scriptchecks/jk/forms49.py: 9 plants 20 controls across two selectors',sha256=hashlib.sha256(f.read_bytes()).hexdigest())
 status=gov.decide(None,None,[])[0];assert status=='on'
 regs.append(dict(by='JP KR mechanical checks registration',cell='*',decision='registered',detector=d,evidence=e,floor=gov.FLOOR,mode='registered',reason=reason,rule='new-detector intake (detect/newdet.py)',status=status,t=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())))
with open('.refresh.lock','a') as lk:
 fcntl.flock(lk,fcntl.LOCK_SH)
 with open(gov.REG,'a') as f:
  fcntl.flock(f,fcntl.LOCK_EX);assert all((r['detector'],'*') not in gov.register() for r in regs)
  for r in regs:f.write(json.dumps(r)+'\n')
  f.flush();os.fsync(f.fileno())
print([(r['detector'],newdet.registered()[r['detector']]['status']) for r in regs])
