from pathlib import Path
import sys,json,re,hashlib,duckdb as d,fcntl,time
sys.path.append(str(Path.cwd()));import newdet
P=Path('../scriptchecks/dp006').resolve();sys.path.insert(0,str(P));import rule
H=lambda b:hashlib.sha256(b).hexdigest();get=lambda n:json.loads((P/n).read_bytes())
for line in (P/'SHA256SUMS').read_text().splitlines():
 h,n=line.split();assert H((P/n).read_bytes())==h
spec=Path('../spec/ERROR-STANDARD.html').read_bytes();assert H(spec)=='c197fe65d35b9083b9913184980f1ef599b52bc0f18826763a8b33b9fdafb4a7';v=json.loads(re.search('id="spec">(.*?)</script>',spec.decode())[1])['version']
frame=get('sample.json');z,=frame['sample'];assert frame['total']==1
det='dp006-point';version='20261219.1';f='nd-'+det+'-01.json';kind='Wrong references';key='dp006:'+z['key']
d.sql('set threads=1');d.sql("set memory_limit='1GB'");b=Path('../../index/fr');m=json.load(open(b/'META.json'));root=Path('../../corpora')/m['corpus_repo']
assert z['c']==m['corpus_commit'] and z['u'].encode() in (root/z['a']/'index.md').read_bytes()
ps=[z['p'],z['target']]
for tab in ['ledger/all','ledger/links']:
 assert not d.execute(f"select prov from '{tab}.parquet' where prov in (select unnest(?))",[ps]).fetchall(),tab
assert not any(x['prov'] in ps for x in newdet.incoming()[1])
assert d.execute(f"select status from '{b}/acts.parquet' where act_id=?",[z['a']]).fetchall()==[('in-force',)]
def pin(p,file,sha):
 (t,),=d.execute(f"select text from '{b}/provisions.parquet' where act_id=? and prov_id=? and file=? and quality='ok' and in_force_to is null",[z['a'],p,file]).fetchall()
 raw=(root/file).read_bytes();tb=t.encode();assert H(tb)==sha and raw.count(tb)==1
 assert raw.startswith(('# Article '+p.split('#art:')[1].upper()+'\n').encode()),raw[:40]
 return t,dict(file=file,sha=H(raw),start=raw.index(tb),stop=raw.index(tb)+len(tb))
t,z['source_file']=pin(z['p'],z['f'],z['src']);target,z['target_file']=pin(z['target'],z['tf'],z['dst'])
assert rule.closed(target)==z['end'] and any(n>z['end'] and z['target']==z['a']+'#art:'+k and list(mm.span())==z['span'] and mm[0]==z['words'] for mm,k,n in rule.refs(t))
w=z['words'].encode();assert t.encode().count(w)==1;start=t.encode().index(w);z['start']=z['source_file']['start']+start;z['stop']=z['start']+len(w);z['id']=key
pins=[dict(version=v,key=key,provision_sha256=z['src'],utf8_start=start,utf8_end_exclusive=start+len(w),occurrences=1,quote_sha256=H(w))]
row=dict(key=key,cc='fr',part='national',unit='fr',level=z['v'],lang='fr',act=z['a'],prov=z['p'],kind=kind,words=z['words'],url=z['u'],evidence=H(w),why='Check the point range against the complete list in R. 2142-29 of the same code and version.',first=None,checked=[],found_by=['script'],status='flag',scope='law',observations=1.,ambiguous=False,detector=det,version=version,also=[])
newdet.check(row,det);print('both spans, closure, live collision and intake schema PASS')
keys=[key];plan=dict(rule=det,pool='FR numbered point; short pilot only',seed=frame['seed'],count=1,promoted_ids=keys,random_sample_50=keys,read=0,real=0,verdict='pending',proof_file=str(P/'proof.json'))
for name,data in [('proof.json',[z]),('coordinates-v2.json',pins),('plan.json',plan),('scs-dp006-rank.json',dict(keys=keys))]:
 if '--prep' in sys.argv:
  with open(P/name,'x') as o:json.dump(data,o,sort_keys=True)
 else:assert get(name)==data
if '--pilot' not in sys.argv:sys.exit()
info=dict(release=version+' '+str(P/'SHA256SUMS')+' sha256 '+H((P/'SHA256SUMS').read_bytes()),inbox='inbox/'+f,kinds=['Wrong references'],measure=None,fixtures=dict(file=str(P/'rule.py'),planted=2,found=2,controls=9,controls_clear=9,languages=['fr']),regression=dict(file=str(P/'proof.json'),additive=True,unchanged_base=True,exact_duplicate_overlap=0),basis='Short seeded pilot only. Verify list and reference.')
with open('.refresh.lock','a') as lock,open(newdet.REG,'a+') as reg:
 fcntl.flock(lock,fcntl.LOCK_SH|fcntl.LOCK_NB);fcntl.flock(reg,fcntl.LOCK_EX);assert det not in newdet.registered() and not (Path('inbox')/f).exists()
 with open(P/f,'x') as o:json.dump([row],o)
 item=dict(by='scs-dp006-190720',cell='*',decision='registered',detector=det,evidence=info,floor=0.02,mode='registered',reason='French same-code point references; unread pilot only.',rule='new-detector intake (detect/newdet.py)',status='on',t=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
 reg.write(json.dumps(item)+'\n');reg.flush();print(item['t'])
