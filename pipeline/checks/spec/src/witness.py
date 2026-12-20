"""Closed profile. No user-provided issuer, definition, premise, value or reading."""
from pathlib import Path
import collections,hashlib,json,subprocess,sys
H=lambda b:hashlib.sha256(b).hexdigest()
# External custody here means separate job and reviewed hash; not a signature.
issuers={'1dd1bae21171982c563579ee882341b1e90888aee4dd9d9ad64f768433b17ab7':('proof-audit','formal-bulk')}
checks={2:'band',5:'cal',11:'week'}
def require(cond,reason):
 if not cond: raise ValueError(reason)
def pinned(data,checker):
 issuersFor=issuers.get(H(data))
 require(issuersFor and checker not in issuersFor,'unregistered or shared author')
 return json.loads(data)
def exercise(rows,program='./printed'):
 for tag,mode in checks.items():
  chosen=[r for r in rows if r[-2][0]==tag]
  require({r[-1] for r in chosen}=={True,False},'one-sided profile')
  require(len(set(r[5] for r in chosen))==len(chosen),'repeat evidence')
  data=''.join('@ '+sha+'\n'+span+' '+','.join(map(str,fields[1:]))+'\n' for i,card,sha,a,b,span,fields,_ in chosen)
  out=subprocess.run([program,mode],input=data,text=True,capture_output=True,timeout=10,check=True).stdout.splitlines()
  require(out and out.pop()==f'end {mode} {len(chosen)}','unfinished')
  for row,(i,card,sha,a,b,span,fields,expected) in zip(out,chosen,strict=True):
   require(row==f'{span} {int(expected)} {mode} edition=formal-bulk-v2/snapshot/{sha} day=unknown subject=extracted-facts completeness=copy-unverified reading=printed savings=all-unchecked','unmet guard or verdict drift')
  print('anchored controls',mode,len(out),sum(r[-1] for r in chosen),H(('\n'.join(out)+'\n').encode()))

def reject(test):
 try:test()
 except (ValueError,subprocess.CalledProcessError):return
 raise RuntimeError('admitted mutation')
if __name__=='__main__':
 from bench import digest,pin
 require(digest('printed')==pin,'wrong build')
 data=Path('panel.json').read_bytes(); rows=pinned(data,'lawspec')
 reject(lambda:pinned(data,'proof-audit'));reject(lambda:pinned(data,'formal-bulk'))
 reject(lambda:pinned(data+b' ','lawspec'));reject(lambda:pinned(b'{"issuer":"proof-audit"}','lawspec'))
 exercise(rows)
 reject(lambda:exercise([r for r in rows if r[-1]]))
 altered=json.loads(data); next(r for r in altered if r[-2][0]==2)[-2][2]=-1
 reject(lambda:exercise(altered));reject(lambda:exercise(rows,'/bin/true'))
 flipped=json.loads(data); q=next(r for r in flipped if r[-2][0]==2);q[-1]=not q[-1]
 reject(lambda:exercise(flipped))
 print('8/8 negative custody, coverage, guard, program and expectation tests rejected')
