"""Build lock: physical lines, including layout. Hashes catch same-size edits too."""
from pathlib import Path
import csv,hashlib,io,re,sys
slices={'Numbering':['Sequence'],'Bounds':['Cells'],'Calendar':['Civil'],'Week':['Civil','Calendar']}
old={'Numbering':['Literal'],'Bounds':['Intervals','Checks'],'Calendar':['Literal'],'Week':['Literal','Checks']}
shared={'Main','Packets','Page'}
headers=['ClaimTheorems','DispatchTheorems']
def check(test,why):
 if not test:raise ValueError(why)
def data(f):return Path(f).read_bytes()
def n(f):return len(data(f).splitlines())
def table():
 out=io.StringIO(); writer=csv.writer(out,lineterminator='\n'); add=writer.writerow
 add(['scope','name','before','after','counted (after)'])
 full=set();prev=set();claims=[]
 for mod,deps in slices.items():
  a={'prior/Replay.lean',*('prior/Juris/'+t+'.lean' for t in old[mod])}
  b={mod,*deps,*shared}
  full.update(b);prev.update(a)
  for tag,root in zip(['correct','sent'],headers):
   hd=[line for line in data(root+'.lean').decode().splitlines() if line.startswith('theorem '+mod+'.'+tag+' ')]
   check(len(hd)==1 and re.search(r' :=( by)?$',hd[0]),'not a single-line claim: '+mod)
   claims.append(hd[0])
  add(['focused',mod,sum(map(n,a)),2+sum(n(f+'.lean') for f in b),' '.join(sorted(b))+' + 2 statements'])
 # Enumerate the pinned import graph; audit checks actual module imports in Lean too.
 reached=set();todo=['Main','Packets']
 while todo:
  m=todo.pop()
  if m=='Init' or m in reached:continue
  reached.add(m);todo+=re.findall(r'^import (\S+)\s*$',data(m+'.lean').decode(),flags=re.M)
 check(reached==full,'local import closure changed')
 total=len(claims)+sum(n(f+'.lean') for f in full)
 add(['union','four checks',sum(map(n,prev)),total,' '.join(sorted(full))+' + 8 statements'])
 prior=list(Path('prior').rglob('*.lean'))
 add(['imports','whole local tree',sum(map(n,prior)),total,'local closure from Replay before; Main + Packets after; statements'])
 for group,files in [('rules',[f+'.lean' for f in sorted(full)]),('other definitions',['Library.lean','Certificates.lean']),('measurement',['project.py','bench.py','compare.py']),('build',['Audit.lean','Review.lean','Driver.py','split.py','count.py','build','link','replay','witness.py'])]:
  add([group,'subtotal','',sum(map(n,files)),' '.join(files)])
  for f in files:add([group,f,'',n(f),''])
 add(['statements','correct and sent','',len(claims),'one line each, not proof scripts'])
 # Outside contracts do not accept any new source constants or changed policy by default.
 files=[m+'.lean' for m in sorted(full)]+['Review.lean','Library.lean','Certificates.lean','Audit.lean','PRIOR.sha256','lean-toolchain','panel.json','build','link','replay','project.py','bench.py','compare.py','witness.py','Driver.py','split.py','count.py']
 hashit=lambda b:hashlib.sha256(b).hexdigest()
 lock=''.join(hashit(data(f))+'  '+f+'\n' for f in files)
 lock+=hashit('\n'.join(claims).encode())+'  --8-statements--\n'
 return out.getvalue().encode(),lock.encode()
if __name__=='__main__':
 csvBytes,lock=table()
 if sys.argv[1:]==['--proposal']:
  Path('lines.csv.proposal').write_bytes(csvBytes);Path('profile.lock.proposal').write_bytes(lock)
 else:
  check(sys.argv[1:]==[],'unexpected arguments')
  check(csvBytes==data('lines.csv'),'line budget changed')
  check(lock==data('profile.lock'),'profile changed; new evidence review required')
  print('counts & profile OK');print('\n'.join(csvBytes.decode().splitlines()[:7]))
