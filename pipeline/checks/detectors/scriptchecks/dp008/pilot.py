from pathlib import Path
import sys,json,re,hashlib,duckdb as d,fcntl,time
sys.path.append(str(Path.cwd()));import newdet
P=Path('../scriptchecks/dp008').resolve();sys.path.insert(0,str(P));import rule
H=lambda b:hashlib.sha256(b).hexdigest();get=lambda n:json.loads((P/n).read_bytes())
for line in (P/'SHA256SUMS').read_text().splitlines():
 h,n=line.split();assert H((P/n).read_bytes())==h
spec=Path('../spec/ERROR-STANDARD.html').read_bytes();assert H(spec)=='c197fe65d35b9083b9913184980f1ef599b52bc0f18826763a8b33b9fdafb4a7';v=json.loads(re.search('id="spec">(.*?)</script>',spec.decode())[1])['version']
frame=get('sample.json');z,=frame['sample'];assert frame['total']==1
det='dp008-alinea';version='20261219.1';f='nd-'+det+'-01.json';kind='Wrong references';key='dp008:'+z['key']
d.sql('set threads=1');d.sql("set memory_limit='1GB'");b=Path('../../index/pt');m=json.load(open(b/'META.json'));root=Path('../../corpora')/m['corpus_repo']
assert z["c"]==m["corpus_commit"]
ps=[z['p'],z['target']]
for tab in ['ledger/all','ledger/links']:
 assert not d.execute(f"select prov from '{tab}.parquet' where prov in (select unnest(?))",[ps]).fetchall(),tab
assert not any(x['prov'] in ps for x in newdet.incoming()[1])
assert d.execute(f"select official_url from '{b}/acts.parquet' where act_id=? and in_force_to is null",[z["a"]]).fetchall()==[(z["u"],)]
def pin(p,file,sha):
 (t,),=d.execute(f"select text from '{b}/provisions.parquet' where act_id=? and prov_id=? and file=? and quality='ok' and in_force_to is null",[z['a'],p,file]).fetchall()
 raw=(root/file).read_bytes();tb=t.encode();assert H(tb)==sha and raw.count(tb)==1
 assert raw[:raw.index(tb)].endswith(("\nArtigo "+p.split("#art:")[1]+".º\n").encode())
 return t,dict(file=file,sha=H(raw),start=raw.index(tb),stop=raw.index(tb)+len(tb))
t,z['source_file']=pin(z['p'],z['f'],z['src']);target,z['target_file']=pin(z['target'],z['tf'],z['dst'])
assert rule.closed(target,None)==z["end"] and any(num is None and n>z["end"] and z["target"]==z["a"]+"#art:"+k and list(mm.span())==z["span"] and mm[0]==z["words"] for mm,k,num,n in rule.refs(t))
w=z['words'].encode();assert t.encode().count(w)==1;start=t.encode().index(w);z['start']=z['source_file']['start']+start;z['stop']=z['start']+len(w);z['id']=key
pins=[dict(version=v,key=key,provision_sha256=z['src'],utf8_start=start,utf8_end_exclusive=start+len(w),occurrences=1,quote_sha256=H(w))]
row=dict(key=key,cc='pt',part='national',unit='pt',level=z['v'],lang='pt',act=z['a'],prov=z['p'],kind=kind,words=z['words'],url=z['u'],evidence=H(w),why='Check the letter references against the complete list in Artigo 69.º in the published edition.',first=None,checked=[],found_by=['script'],status='flag',scope='law',observations=1.,ambiguous=False,detector=det,version=version,also=[])
newdet.check(row,det);print('both spans, closure, live collision and intake schema PASS')
keys=[key];plan=dict(rule=det,pool='PT list letter; short pilot only',seed=frame['seed'],count=1,promoted_ids=keys,random_sample_50=keys,read=0,real=0,verdict='pending',proof_file=str(P/'proof.json'))
for name,data in [('proof.json',[z]),('coordinates-v2.json',pins),('plan.json',plan),('scs-dp008-rank.json',dict(keys=keys))]:
 if '--prep' in sys.argv:
  with open(P/name,'x') as o:json.dump(data,o,sort_keys=True)
 else:assert get(name)==data
if '--pilot' not in sys.argv:sys.exit()
info=dict(release=version+' '+str(P/'SHA256SUMS')+' sha256 '+H((P/'SHA256SUMS').read_bytes()),inbox='inbox/'+f,kinds=['Wrong references'],measure=None,fixtures=dict(file=str(P/'rule.py'),planted=2,found=2,controls=9,controls_clear=9,languages=['pt']),regression=dict(file=str(P/'proof.json'),additive=True,unchanged_base=True,exact_duplicate_overlap=0),basis='Short seeded pilot only. Verify list and reference.')
with open('.refresh.lock','a') as lock,open(newdet.REG,'a+') as reg:
 fcntl.flock(lock,fcntl.LOCK_SH|fcntl.LOCK_NB);fcntl.flock(reg,fcntl.LOCK_EX);assert det not in newdet.registered() and not (Path('inbox')/f).exists()
 with open(P/f,'x') as o:json.dump([row],o)
 item=dict(by='scs-dp008-190730',cell='*',decision='registered',detector=det,evidence=info,floor=0.02,mode='registered',reason='Portuguese same-act letter references; unread pilot only.',rule='new-detector intake (detect/newdet.py)',status='on',t=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
 reg.write(json.dumps(item)+'\n');reg.flush();print(item['t'])
