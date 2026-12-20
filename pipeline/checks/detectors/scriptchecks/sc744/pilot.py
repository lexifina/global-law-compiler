from pathlib import Path
import sys;sys.path.append(str(Path.cwd()))
import sys,json,re,hashlib,duckdb as d,newdet,fcntl,time
P=Path('../scriptchecks/sc744').resolve();sys.path.insert(0,str(P));import join,plant
H=lambda b:hashlib.sha256(b).hexdigest();get=lambda n:json.loads((P/n).read_bytes())
for line in (P/'SHA256SUMS').read_text().splitlines():
 h,n=line.split();assert H((P/n).read_bytes())==h
spec=Path('../spec/ERROR-STANDARD.html').read_bytes();assert H(spec)=='c197fe65d35b9083b9913184980f1ef599b52bc0f18826763a8b33b9fdafb4a7';v=json.loads(re.search('id="spec">(.*?)</script>',spec.decode())[1])['version']
order=get('drawB.json')['order'];frame={H(str((x['cc'],x['prov'],x['words'],x['ph'])).encode()):(x,g) for x,g in get('second.json')};assert len(frame)==14
ps=[frame[k][0]['prov'] for k in order];det='sc744-date';version='20261219.1';f='nd-'+det+'-01.json';kind='Wrong references'
d.sql('set threads=1');d.sql("set memory_limit='1200MB'");b=Path('../../index/fr');m=json.load(open(b/'META.json'));root=Path('../../corpora')/m['corpus_repo']
used=set()
for tab in ['ledger/all','ledger/links']:used.update(r[0] for r in d.execute(f"select prov from '{tab}.parquet' where prov in (select unnest(?))",[ps]).fetchall())
used.update(x['prov'] for x in newdet.incoming()[1]);rows=[];pins=[];proof=[]
def source(a):
 ix=(root/a/'index.md').read_bytes();url,=set(re.findall(r'https://www.legifrance.gouv.fr/[^\s)\]<>]*LEGITEXT\d+',ix.decode()));return ix,url
for i,id in enumerate(order):
 z,g=frame[id];key='sc744:'+id;a,u,j,dt,wt=g
 if z['prov'] in used:print(i,'occupied');continue
 if re.search('(?i)statut particulier|indemnités|officiers',u):print(i,'scope');continue
 if i in (3,4):print(i,"staff scope");continue
 assert d.execute(f"select status from '{b}/acts.parquet' where act_id=?",[z["act"]]).fetchall()==[("in-force",)]
 (t,),=d.execute(f"select text from '{b}/provisions.parquet' where act_id=? and prov_id=? and file=?",[z['act'],z['prov'],z['file']]).fetchall()
 tb=t.encode();raw=(root/z['file']).read_bytes();w=z['words'].encode();ix,url=source(z['act']);tx,tu=source(a)
 if '--diag' in sys.argv:print(i,raw.count(tb),tx.count(wt.encode()),raw.decode()[:48],t[max(0,t.index(z['words'])-35):t.index(z['words'])+95]);continue
 assert z['commit']==j==m['corpus_commit'] and H(tb)==z['ph'] and raw.count(tb)==tb.count(w)==1
 assert [(k,s,h) for k,s,h,_ in join.check(t,{tuple(z['id']):[g]})]==[(tuple(z['id']),z['dt'],z['words'])]
 assert tx.startswith(('# '+u).encode()) and tx.count(wt.encode())==1 and ('Date du texte : '+dt).encode() in tx
 assert raw.startswith(('# Article '+z['prov'].split('#art:')[1]+'\n').encode())
 start=raw.index(tb)+tb.index(w);assert raw[start:start+len(w)]==w
 z.update(key=key,url=url,index_sha=H(ix),start=start,stop=start+len(w),sha=H(raw),wh=H(w),target=dict(act=a,file=a+'/index.md',url=tu,sha=H(tx),words=wt,wh=H(wt.encode()),start=2,stop=2+len(wt.encode()),date=dt))
 pins.append(dict(version=v,key=key,provision_sha256=z['ph'],utf8_start=tb.index(w),utf8_end_exclusive=tb.index(w)+len(w),occurrences=1,quote_sha256=z['wh']))
 row=dict(key=key,cc='fr',part='national',unit='fr',level=z['level'],lang='fr',act=z['act'],prov=z['prov'],kind=kind,words=z['words'],url=url,evidence=H(w),why='Check instrument identity and date against the numbered title and the publisher: '+wt+' '+tu,first=None,checked=[],found_by=['script'],status='flag',scope='law',observations=1.,ambiguous=False,detector=det,version=version,also=[])
 newdet.check(row,det);rows.append(row);proof.append(z)
if '--diag' in sys.argv:sys.exit()
keys=[z['key'] for z in rows];assert len(keys)==5
plan=dict(rule=det,pool='French signature dates vs numbered target; pilot only',seed=get('drawB.json')['seed'],count=len(keys),promoted_ids=keys,random_sample_50=keys,read=0,real=0,verdict='pending',proof_file=str(P/'proof.json'))
for name,data in [('proof.json',proof),('coordinates-v2.json',pins),('plan.json',plan),('scs-sc744-rank.json',dict(keys=keys))]:
 if '--prep' in sys.argv:
  with open(P/name,'x') as o:json.dump(data,o,sort_keys=True)
 else:assert get(name)==data
if '--pilot' not in sys.argv:sys.exit()
info=dict(release=version+' '+str(P/'SHA256SUMS')+' sha256 '+H((P/'SHA256SUMS').read_bytes()),inbox='inbox/'+f,kinds=['Wrong references'],measure=None,fixtures=dict(file=str(P/'plant.py'),planted=3,found=3,controls=21,controls_clear=21,languages=['fr']),regression=dict(file=str(P/'proof.json'),additive=True,unchanged_base=True,exact_duplicate_overlap=0),basis='Short seeded pilot only. Verify number, title and date.')
with open('.refresh.lock','a') as lock,open(newdet.REG,'a+') as reg:
 fcntl.flock(lock,fcntl.LOCK_SH|fcntl.LOCK_NB);fcntl.flock(reg,fcntl.LOCK_EX);assert det not in newdet.registered() and not (Path('inbox')/f).exists()
 with open(P/f,'x') as o:json.dump(rows,o)
 item=dict(by='scs-sc744-190230',cell='*',decision='registered',detector=det,evidence=info,floor=0.02,mode='registered',reason='French instrument date mismatches; unread pilot only.',rule='new-detector intake (detect/newdet.py)',status='on',t=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()))
 reg.write(json.dumps(item)+'\n');reg.flush();print(item['t'])
