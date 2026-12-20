from pathlib import Path
import sys,json,re,hashlib,duckdb as d,newdet,fcntl,time
P=Path('../scriptchecks/sc489').resolve();sys.path.insert(0,str(P));import count,plant
H=lambda b:hashlib.sha256(b).hexdigest();get=lambda n:json.loads((P/n).read_bytes())
for line in (P/'SHA256SUMS').read_text().splitlines():
 h,n=line.split();assert H((P/n).read_bytes())==h
spec=Path('../spec/ERROR-STANDARD.html').read_bytes();assert H(spec)=='c197fe65d35b9083b9913184980f1ef599b52bc0f18826763a8b33b9fdafb4a7';v=json.loads(re.search('id="spec">(.*?)</script>',spec.decode())[1])['version']
z,=get('count.json');id,=get('corder.json')['order'];assert id==H(str((z['cc'],z['prov'],z['words'],z['ph'])).encode());key='sc489:'+id
ps=[z['prov']];det='sc489-card';version='20261219.1';f='nd-'+det+'-01.json';kind='Numbers and dates'
d.sql('set threads=1');d.sql("set memory_limit='1200MB'");b=Path('../../index/fr');m=json.load(open(b/'META.json'));root=Path('../../corpora')/m['corpus_repo']
(t,),=d.execute(f"select text from '{b}/provisions.parquet' where act_id=? and prov_id=? and file=?",[z['act'],z['prov'],z['file']]).fetchall()
tb=t.encode();raw=(root/z['file']).read_bytes();w=z['words'].encode();ix=(root/z['act']/'index.md').read_bytes();url,=set(re.findall(r'https://www.legifrance.gouv.fr/[^\s)\]<>]*LEGITEXT\d+',ix.decode()))
assert z['commit']==m['corpus_commit'] and H(tb)==z['ph'] and raw.count(tb)==tb.count(w)==1
assert [(x,y,h) for _,bad,x,y,h,pos in count.scan(t) if bad]==[(z['x'],z['z'],z['words'])]
start=raw.index(tb)+tb.index(w);assert raw[start:start+len(w)]==w
z.update(key=key,url=url,index_sha=H(ix),start=start,stop=start+len(w),sha=H(raw),wh=H(w))
pin=dict(version=v,key=key,provision_sha256=z['ph'],utf8_start=tb.index(w),utf8_end_exclusive=tb.index(w)+len(w),occurrences=1,quote_sha256=z['wh'])
row=dict(key=key,cc='fr',part='national',unit='fr',level=z['level'],lang='fr',act=z['act'],prov=z['prov'],kind=kind,words=z['words'],url=url,evidence=H(w),why='Compare stated quantity with the complete list; check grouping and applicability.',first=None,checked=[],found_by=['script'],status='flag',scope='law',observations=1.,ambiguous=False,detector=det,version=version,also=[])
newdet.check(row,det);rows=[row]
for tab in ['ledger/all','ledger/links']:assert not d.execute(f"select prov from '{tab}.parquet' where prov in (select unnest(?))",[ps]).fetchall()
assert not any(x['prov'] in ps for x in newdet.incoming()[1]);print(key,url,start,len(w))
plan=dict(rule=det,pool='French closed category counts; pilot only',seed=get('corder.json')['seed'],count=1,promoted_ids=[key],random_sample_50=[key],read=0,real=0,verdict='pending',proof_file=str(P/'proof.json'))
for name,data in [('proof.json',[z]),('coordinates-v2.json',[pin]),('plan.json',plan),('scs-sc489-rank.json',dict(keys=[key]))]:
 if '--prep' in sys.argv:
  with open(P/name,'x') as o:json.dump(data,o,sort_keys=True)
 else:assert get(name)==data
if '--pilot' not in sys.argv:sys.exit()
info=dict(release=version+' '+str(P/'SHA256SUMS')+' sha256 '+H((P/'SHA256SUMS').read_bytes()),inbox='inbox/'+f,kinds=['Numbers and dates'],measure=None,fixtures=dict(file=str(P/'plant.py'),planted=2,found=2,controls=8,controls_clear=8,languages=['fr']),regression=dict(file=str(P/'proof.json'),additive=True,unchanged_base=True,exact_duplicate_overlap=0),basis='Short seeded pilot only. Verify grouping and scope.')
with open('.refresh.lock','a') as lock,open(newdet.REG,'a+') as reg:
 fcntl.flock(lock,fcntl.LOCK_SH|fcntl.LOCK_NB);fcntl.flock(reg,fcntl.LOCK_EX);assert det not in newdet.registered() and not (Path('inbox')/f).exists()
 with open(P/f,'x') as o:json.dump(rows,o)
 item=dict(by='scs-sc489-190220',cell='*',decision='registered',detector=det,evidence=info,floor=0.02,mode='registered',reason='French closed list quantities; unread pilot only.',rule='new-detector intake (detect/newdet.py)',status='on',t=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
 reg.write(json.dumps(item)+'\n');reg.flush();print(item['t'])
