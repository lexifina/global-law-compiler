import fcntl,sys,os,json,time,hashlib
from pathlib import Path
import admit,newdet
from governor import governor as gov
J=Path('../scriptchecks/jk');assert gov.FLOOR==0.02
regs=[]
for d,n,b,reason in [('jk-mark',9,9,'Double ideographic punctuation or doubled comma/period after Hangul (not ellipsis)'),('jk-dup',4,4,'Japanese repeated contiguous submission object phrase with particle'),('jk-pair',13,10,'Single unmatched Korean title mark after stack cancellation; box tables excluded')]:
 f=J/f'nd-{d}-31.json';rows=json.load(open(f));assert len(rows)==n and not Path('inbox',f.name).exists()
 for x in rows:
  assert x['kind'] in admit.open_kinds and x['kind'] not in admit.blocked;newdet.check(x,d)
 m=dict(read=n,real=b,unclear=n-b,artefact=0,basis='held context only; selected pattern review, not official precision or reader confirmations')
 e=dict(kinds=[rows[0]['kind']],inbox='inbox/'+f.name,measure=None,intake_self_measure=m,fixtures='scriptchecks/jk/fixtures.py: native JP 7/7 KR 8/8 plus release 8/8 and corresponding clear controls',sha256=hashlib.sha256(f.read_bytes()).hexdigest())
 status=gov.decide(None,None,[])[0];assert status=='on'
 regs.append(dict(by='JP KR mechanical checks registration',cell='*',decision='registered',detector=d,evidence=e,floor=gov.FLOOR,mode='registered',reason=reason,rule='new-detector intake (detect/newdet.py)',status=status,t=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())))
with open('.refresh.lock','a') as lk:
 fcntl.flock(lk,fcntl.LOCK_SH)
 with open(gov.REG,'a') as f:
  fcntl.flock(f,fcntl.LOCK_EX);assert all((r['detector'],'*') not in gov.register() for r in regs)
  for r in regs:f.write(json.dumps(r)+'\n')
  f.flush();os.fsync(f.fileno())
print([(r['detector'],newdet.registered()[r['detector']]['status']) for r in regs])
