"""Read-only comparison of local artifacts with the two runs. No proof loading."""
from budget import *
import json,tarfile,math,ast
pinned='9a4e36221176a39ca456c299d809afba25ac8f89a193d3433221f9e627fbe663'
old='08c8995e5ff9088456fc91457aa1a7fa4a7dd170d9c00c2f97298821439fdad8'
def lines(f):return get(f).decode().splitlines()
def replay():
 meta=lines('build.log');expect={'reader':pinned}
 need(meta[:6]==['b9bd52494744880e7d99b2744b7da5225bebe45a55d07b6448b163ad580ed927  kit-12767-files']+['compile '+m for m in modules],'kit or build')
 need(meta[6:8]==["'Facts."+k+"' depends on axioms: [propext, Classical.choice, Quot.sound]" for k in ['sent','allSent']],'axioms')
 need(meta[8:9]==[pinned+'  reader'] and len(meta)==19,'reader')
 for i,m in enumerate(modules):
  j=9+2*i;need(meta[j]=='replaying '+m,'missing replay '+m)
  h,f=meta[j+1].split('  ');need(f==m+'.olean','object '+m);expect[f]=h
 with tarfile.open('saved.tar.gz','r:gz') as arc:
  for t in arc:
   need(t.isfile() and t.name in expect and t.size<2**22,'archive '+t.name)
   need(sha(arc.extractfile(t).read())==expect.pop(t.name),'bytes '+t.name)
 need(not expect,'missing object')
 log=lines('../strict/base.log');fixed=manifest('fixed.sha256');n=0
 for f,d in fixed.items():
  if not f.endswith('.olean'):continue
  m=f[3:-6];i=log.index('replaying '+m);need(log[i+1]==f'rechecked {m} {d}  {m}.olean','parent replay '+m);n+=1
 need(n==19,'parent count');print('19 base replay digests / 5 new replays and 1 program in archive OK')
def compare():
 data=json.loads(get('bench.json'));log=lines('bench.log');np=data['provisions'];need(np==5261343 and data['parts']==2048 and data['reader']==pinned,'scope')
 need(log[0]=='start '+data['start'] and log[-1]=='done '+data['end'] and log[8]=='2048 5261343','timing')
 refs=Path('../evidence') if Path('../evidence').is_dir() else Path('../../receipts')
 pins=manifest('../bound/root.sha256');total=0
 for file in ['editions.json.gz']+[m+'.bench.json' for m in ['seq','band','cal','week']]:
  b=get(refs/file);need(sha(b)==pins['evidence/'+file],'receipt '+file)
  if file.endswith('.gz'):continue
  r=json.loads(b);m=file.split('.')[0];need(r['mode']==m and r['program']==old,'old program')
  for k in ['inputs','stdout']:
   d,size=data['equal'][m][k];need(r[k]==d and f'{m} {k} {size} {d} equal True' in log,'comparison '+m+k);total+=size
 need(total==6002673570,'length sum')
 print('2048 partitions / 5261343 records / 8 stream digests equal to frozen receipts /',total,'bytes')
 for stage in ['process','including_hash']:
  x=data[stage];need(math.isclose(x['wall']*1e6/np,x['per_million']),'time')
  need(math.isclose(sum(x[k] for k in ('python','lean_user','lean_sys'))*1e6/np/3600,x['core_h_per_million']),'cpu')
  if stage=='process':
   for k,v in ast.literal_eval(log[9].removeprefix('processed ')).items():need(x[k]==v,'log time')
  print(stage,round(x['per_million'],5),'s/M',round(x['core_h_per_million'],8),'core h/M')
if __name__=='__main__':
 check()
 if sys.argv[1:]!=['--fresh']:
  pins=manifest('results.sha256');need(set(pins)==set('build.log challenge.log adversary.log bench.log bench.json saved.tar.gz'.split()),'product list')
  for f,d in pins.items():need(sha(get(f))==d,'product '+f)
 need(len(lines('adversary.log'))==6 and lines('adversary.log')[0]=='positive pass','shell test')
 need(lines('challenge.log')==['4 exact input and 4 output controls: 12 votes incl both signs; 4 empty answers','reader refused 26 bad streams'],'controls')
 replay();compare()
