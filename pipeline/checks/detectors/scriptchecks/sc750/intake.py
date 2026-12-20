from pathlib import Path
import sys,hashlib,json,time,fcntl,subprocess
P=Path('../scriptchecks/sc750').resolve();sys.path.insert(0,str(P))
import newdet,duckdb as d
import test,ctest,cross,d1
H=lambda b:hashlib.sha256(b).hexdigest();get=lambda p:json.loads((P/p).read_bytes())
det='sc750-domref';f='nd-'+det+'-01.json';version='20261219.2'
for l in (P/'pilot.sha256').read_text().splitlines():
 sha,n=l.split();assert H((P/n).read_bytes())==sha
pairs=get('pairs.json');rows=get(f);coords=get('coordinates-v2.json');assert len(pairs)==len(rows)==len(coords)==3
assert [r['key'] for r in rows]==get('pilot.json')['random_sample_50']+get('gpilot.json')['random_sample_50']
assert H(Path('../spec/ERROR-STANDARD.html').read_bytes())=='c197fe65d35b9083b9913184980f1ef599b52bc0f18826763a8b33b9fdafb4a7'
d.sql('set threads=1');d.sql("set memory_limit='1500MB'")
for row,x in zip(rows,pairs):
 newdet.check(row,det);assert row['version']==version and row['key']==x['key'] and row['words']==x['host']['words'] and row['prov']==x['host']['prov']
 c=row['cc'];b=Path('../../index')/c;m=json.load(open(b/'META.json'));targets=[]
 for role in ('host','end'):
  z=x[role];t,=d.execute(f"select text from '{b}/provisions.parquet' where act_id=? and prov_id=?",[z['act'],z['prov']]).fetchone();tb=t.encode();w=z['words'].encode();raw=(Path('../../corpora')/m['corpus_repo']/z['file']).read_bytes()
  assert m['corpus_commit']==z['commit'] and raw.count(tb)==tb.count(w)==1 and H(tb)==z['ph'] and H(raw)==z['sha'] and H(w)==z['wh'] and raw[z['start']:z['stop']]==w
  if c=='gr':target,=[k for a,k,n,mt in cross.parse(c,t) if a==role and mt[0]==z['words']]
  else:target,=[k for h,k,r in d1.scan([z['act'],z['prov'],z['file'],z['url'],z['level'],z['year'],z['commit'],t]) if h==(role=='host') and r['words']==z['words']]
  targets.append(target)
  if role=='host':
   pin,=[p for p in coords if p['key']==row['key']];assert pin['provision_sha256']==H(tb) and tb[pin['utf8_start']:pin['utf8_end_exclusive']]==w
 assert targets[0]==targets[1]
ps=[r['prov'] for r in rows];assert len(set(ps))==3
for tab in ['ledger/links','ledger/all']:
 assert not d.execute(f"select prov from '{tab}.parquet' where prov in (select unnest(?))",[ps]).fetchall()
assert not any(r['prov'] in ps for r in newdet.incoming()[1]);print('3 pilot pairs rerun, unique, no prior collisions')
if '--pilot' not in sys.argv:sys.exit()
info=dict(release=version+' '+str(P/'pilot.sha256')+' sha256 '+H((P/'pilot.sha256').read_bytes()),inbox='inbox/'+f,kinds=['Dead references'],measure=None,fixtures=dict(file=str(P/'intake.py'),planted=7,found=7,controls=13,controls_clear=13,languages=['hr','el','sl']),regression=dict(file=str(P/'pairs.json'),additive=True,unchanged_base=True,exact_duplicate_overlap=0),basis='Short censuses only. Readers must establish host force, effective date and scope.')
with open('.refresh.lock','a') as lock,open(newdet.REG,'a+') as reg:
 fcntl.flock(lock,fcntl.LOCK_SH|fcntl.LOCK_NB);fcntl.flock(reg,fcntl.LOCK_EX);assert det not in newdet.registered() and not (Path('inbox')/f).exists()
 item=dict(by='scs-sc750-190110',cell='*',decision='registered',detector=det,evidence=info,floor=0.02,mode='registered',reason='Domestic repeal citations, unread pilot only.',rule='new-detector intake (detect/newdet.py)',status='on',t=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
 reg.write(json.dumps(item)+'\n');reg.flush();print(det,item['t'])
subprocess.run(['bash','deliver.sh',str(P/f),'inbox/'+f],check=True)
