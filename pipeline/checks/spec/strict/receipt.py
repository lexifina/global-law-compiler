"""Verify locally preserved proof objects without loading them. This is not leanchecker."""
from seal import *
import tarfile,re
prior='Sequence Cells Civil Numbering Bounds Calendar Week Page Library GeneralTheorems Certificates CertificateTheorems ClaimTheorems Audit Main Packets DispatchTheorems Review PrintTests'.split()
mid='ReadPage BoundTheorems AppAudit'.split();last=['StrictAudit']+[s[:-5] for s in apps]
reports='results.tsv summary.json usage.jsonl sensitivity.tsv review.txt run.log review.log attack.log ledger.log base.log build.log kernel.log'.split()
programs={'leaf':'2b50fd00a11e484d3938d4983a9b4c61eaf05b5aa3dc127db62f09cad330a375','printed':'08c8995e5ff9088456fc91457aa1a7fa4a7dd170d9c00c2f97298821439fdad8'}
def objects():
 result={}
 for f,names in [('base.log',prior),('kernel.log',mid+last)]:
  lines=get(f).decode().splitlines()
  for i,line in enumerate(lines):
   if not line.startswith('rechecked '):continue
   _,m,h,path=line.split();key=m+'.olean'
   need(m in names and lines[i-1]=='replaying '+m and path==('../bound/' if m in mid else '')+key and key not in result,'missing or duplicate '+key)
   result[key]=h
 need(set(result)=={m+'.olean' for m in prior+mid+last},'kernel coverage');return result

def save():
 for log in ['base.log','build.log']:Path(log).write_bytes(get('../bound/'+log))
 records=objects();src={m+'.olean':prefix+m+'.olean' for ns,prefix in [(prior,'../'),(mid,'../bound/'),(last,'')] for m in ns}
 src.update(leaf='../bound/leaf',printed='../printed')
 with tarfile.open('saved.tar.gz','w:gz',compresslevel=6) as tar:
  for k,p in sorted(src.items()):
   need(H(get(p))==(records|programs)[k],k);tar.add(p,arcname=k,recursive=False)
 Path('results.sha256').write_bytes(seal(reports+['saved.tar.gz','strict.sha256']))

def verifyresults():
 parent();verify('strict.sha256',seal(inputs));verify('claims.sha256',seal(apps));verify('lines.csv',table());verify('results.sha256',seal(reports+['saved.tar.gz','strict.sha256']))
 rows=objects()|programs
 with tarfile.open('saved.tar.gz','r:gz') as tar:
  for x in tar:
   need(x.isfile() and x.name in rows and H(tar.extractfile(x).read())==rows.pop(x.name),'object '+x.name)
 need(not rows,'missing');need(b'exact axiom lists checked 886\n' in get('review.log'),'claims');need(b'strict refused 20\n' in get('attack.log'),'controls');need(b'registration changes refused 4; output refused 24' in get('attack.log'),'edits')
 need(count('usage.jsonl')==881 and count('results.tsv')==882 and count('sensitivity.tsv')==147,'transcript');print('checked 47 proof objects against named replay logs; 2 binaries; 12 outputs; 881 calls; 147 sensitivity rows')
if __name__=='__main__':
 if sys.argv[1:]==['--save']:save()
 else:need(not sys.argv[1:],'args')
 verifyresults()
