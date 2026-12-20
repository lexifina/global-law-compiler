import sys,json,time,hashlib,fcntl,duckdb as d,newdet
from pathlib import Path
P=Path('../scriptchecks/sc234').resolve();sys.path.insert(0,str(P));import test,rule
H=lambda b:hashlib.sha256(b).hexdigest();get=lambda n:json.loads((P/n).read_bytes())
for line in (P/'SHA256SUMS').read_text().splitlines():
 h,n=line.split();assert H((P/n).read_bytes())==h
assert H(Path('../spec/ERROR-STANDARD.html').read_bytes())=='c197fe65d35b9083b9913184980f1ef599b52bc0f18826763a8b33b9fdafb4a7'
det='sc234-d1fr';version='20261219.1';f='nd-'+det+'-01.json';pairs=get('pairs.json');coords=get('coordinates-v2.json');rows=[]
assert [x['key'] for x in pairs]==get('plan.json')['random_sample_50'] and len(pairs)==len(coords)==7
d.sql('set threads=1');d.sql("set memory_limit='1200MB'");b=Path('../../index/fr');m=json.load(open(b/'META.json'));root=Path('../../corpora')/m['corpus_repo']
ps=[r[k]['prov'] for r in pairs for k in ['host','end']];texts=dict(d.execute(f"select prov_id,text from '{b}/provisions.parquet' where prov_id in (select unnest(?))",[ps]).fetchall());assert len(texts)==14
for r,p in zip(pairs,coords):
 targets=[]
 for role in ('host','end'):
  z=r[role];t=texts[z['prov']];tb=t.encode();raw=(root/z['file']).read_bytes();w=z['words'].encode();ix=(root/z['act']/'index.md').read_bytes()
  assert z['commit']==m['corpus_commit'] and H(ix)==z['index_sha'] and z['url'].encode() in ix and H(tb)==z['ph'] and H(raw)==z['sha'] and H(w)==z['wh'] and raw.count(tb)==tb.count(w)==1 and raw[z['start']:z['stop']]==w
  target,=[k for a,k,tail,word in rule.parse(t) if a==role and word==z['words']];targets.append(target)
  if role=='host':assert p['key']==r['key'] and p['provision_sha256']==H(tb) and tb[p['utf8_start']:p['utf8_end_exclusive']]==w
 assert targets[0]==targets[1] and targets[0][1]
 h=r['host'];row=dict(key=r['key'],cc='fr',part='national',unit='fr',level=h['level'],lang='fr',act=h['act'],prov=h['prov'],kind='Dead references',words=h['words'],url=h['url'],evidence=h['wh'],why='Check paired domestic citation and cessation provision, including host currency and effective dates.',first=None,checked=[],found_by=['script'],status='flag',scope='law',observations=1.,ambiguous=False,detector=det,version=version,also=[])
 newdet.check(row,det);rows.append(row)
hs=ps[::2]
for tab in ['ledger/all','ledger/links']:assert not d.execute(f"select prov from '{tab}.parquet' where prov in (select unnest(?))",[hs]).fetchall()
assert not any(x['prov'] in hs for x in newdet.incoming()[1]);print('7 pairs 14 spans verified, zero host collisions')
if '--pilot' not in sys.argv:sys.exit()
info=dict(release=version+' '+str(P/'SHA256SUMS')+' sha256 '+H((P/'SHA256SUMS').read_bytes()),inbox='inbox/'+f,kinds=['Dead references'],measure=None,fixtures=dict(file=str(P/'test.py'),planted=2,found=2,controls=7,controls_clear=7,languages=['fr']),regression=dict(file=str(P/'pairs.json'),additive=True,unchanged_base=True,exact_duplicate_overlap=0),basis='Short seeded pilot only. Current applicability for paired readers.')
with open('.refresh.lock','a') as lock,open(newdet.REG,'a+') as reg:
 fcntl.flock(lock,fcntl.LOCK_SH|fcntl.LOCK_NB);fcntl.flock(reg,fcntl.LOCK_EX);assert det not in newdet.registered() and not (Path('inbox')/f).exists()
 with open(P/f,'x') as o:json.dump(rows,o)
 item=dict(by='scs-sc234-190130',cell='*',decision='registered',detector=det,evidence=info,floor=0.02,mode='registered',reason='French numbered domestic citations; unread pilot only.',rule='new-detector intake (detect/newdet.py)',status='on',t=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
 reg.write(json.dumps(item)+'\n');reg.flush();print(item['t'])
