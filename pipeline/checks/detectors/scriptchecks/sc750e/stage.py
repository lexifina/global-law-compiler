from pathlib import Path
import sys,hashlib,json,time,fcntl,subprocess
P=Path('../scriptchecks/sc750e').resolve();sys.path.insert(0,str(P))
import newdet,duckdb as d,contrast,contrast_test
H=lambda b:hashlib.sha256(b).hexdigest();get=lambda p:json.loads((P/p).read_bytes())
det='sc750-domdate';f='nd-'+det+'-01.json';version='20261219.1'
for l in (P/'pilot.sha256').read_text().splitlines():
 sha,n=l.split();assert H((P/n).read_bytes())==sha
assert H(Path('../spec/ERROR-STANDARD.html').read_bytes())=='c197fe65d35b9083b9913184980f1ef599b52bc0f18826763a8b33b9fdafb4a7'
d.sql('set threads=1');d.sql("set memory_limit='1200MB'")
x,=get('pairs.json');row,=get(f);pin,=get('coordinates-v2.json');newdet.check(row,det)
assert [x['key']]==get('pilot.json')['random_sample_50']==[row['key']]==[pin['key']]
h=x['host'];assert row['version']==version and row['words']==h['words'] and row['prov']==h['prov'] and row['url']==h['url']
b=Path('../../index/hr');m=json.load(open(b/'META.json'));targets=[]
for z in [h]+x['witnesses']:
 t,=d.execute(f"select text from '{b}/provisions.parquet' where act_id=? and prov_id=?",[z['act'],z['prov']]).fetchone();tb=t.encode();w=z['words'].encode();raw=(Path('../../corpora')/m['corpus_repo']/z['file']).read_bytes()
 assert m['corpus_commit']==z['commit'] and raw.count(w)==tb.count(w)==1 and H(tb)==z['ph'] and H(raw)==z['sha'] and H(w)==z['wh'] and raw[z['start']:z['stop']]==w
 if z==h:
  assert raw.count(tb.removesuffix(b'\nPrijenos propisa Europske unije'))==1 and pin['provision_sha256']==H(tb) and tb[pin['utf8_start']:pin['utf8_end_exclusive']]==w
 else:assert raw.count(tb)==1
 k,=[(k,v) for typ,k,v,i,j in contrast.scan('hr',t,contrast.C()) if typ=='eu' and t[i:j]==z['words']];targets.append(k)
assert targets[0][0]==targets[1][0] and targets[1]==targets[2]!=targets[0] and len({z['act'] for z in [h]+x['witnesses']})==3
ps=[row['prov']]
for tab in ['ledger/links','ledger/all']:
 assert not d.execute(f"select prov from '{tab}.parquet' where prov in (select unnest(?))",[ps]).fetchall()
assert not any(r['prov'] in ps for r in newdet.incoming()[1]);print('1 pilot rerun, unique, no prior collisions',targets)
if '--pilot' not in sys.argv:sys.exit()
info=dict(release=version+' '+str(P/'pilot.sha256')+' sha256 '+H((P/'pilot.sha256').read_bytes()),inbox='inbox/'+f,kinds=['Contradictions'],measure=None,fixtures=dict(file=str(P/'stage.py'),planted=6,found=6,controls=15,controls_clear=15,languages=['hr','el','sl']),regression=dict(file=str(P/'pairs.json'),additive=True,unchanged_base=True,exact_duplicate_overlap=0),basis='One date contrast, verify adoption date independently.')
with open('.refresh.lock','a') as lock,open(newdet.REG,'a+') as reg:
 fcntl.flock(lock,fcntl.LOCK_SH|fcntl.LOCK_NB);fcntl.flock(reg,fcntl.LOCK_EX);assert det not in newdet.registered() and not (Path('inbox')/f).exists()
 item=dict(by='scs-sc750-190110',cell='*',decision='registered',detector=det,evidence=info,floor=0.02,mode='registered',reason='Domestic citation date disagreement, unread pilot only.',rule='new-detector intake (detect/newdet.py)',status='on',t=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
 reg.write(json.dumps(item)+'\n');reg.flush();print(det,item['t'])
subprocess.run(['bash','deliver.sh',str(P/f),'inbox/'+f],check=True)
