"""Joint provision scanner, standalone; run in the staged copy only."""
import subprocess
import os,re,json,sys,time,collections,gzip,hashlib,traceback,itertools,importlib
from multiprocessing import Pool
from pathlib import Path
import pyarrow as pa,pyarrow.compute as pc,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
C=collections.Counter
tax=re.compile(Path('scope.re').read_text().strip()+r'|\btass[ae]\b|\b(?:accis[ae]|tribut[oi]|contribuzione fiscale|dogan[ae]|dazi[oi])\b|tributaç|contribuição de melhoria|세금|납세')
private=re.compile(r'(?i)private (?:act|bill)|naturaliz|naturalis|appointment of|nominatif|individual petition|expropriation of|citizenship of|personal relief|personal data of|honoran|réintégration de|nomination de|change of name|namensänderung|einbürgerung|Verleihung der Staatsangehörigkeit|勲章|叙勲|naturalizaç|expropriaç|concessão da nacionalidade|atribuição de nacionalidade|concesión de nacionalidad|changement de nom|nomination (?:au|dans|sur)|nominations? et|déclaration de vacance|promozione di|nomina di|espropriazione')
banned=re.compile(r'(?i)austlii|nzlii|paclii|bailii|saflii|canlii|worldlii|\.lii\.|commonlii|hklii|\.bcn\.cl|leychile|ris\.bka\.gv|coe[-]ecthr')
files='provisions.parquet acts.parquet levels.parquet META.json'.split()
def stamp(p):return hashlib.sha256(str([(s.st_size,s.st_mtime_ns) for s in ((p/f).stat() for f in files)]).encode()).hexdigest()[:28]
def lang(l):return (l or 'und').lower().split(',')[0].split('-')[0].split('_')[0].strip() or 'und'
def cols(p,names):
 for b in pq.ParquetFile(p).iter_batches(columns=names.split(),batch_size=16384,use_threads=False):
  yield from zip(*(b.column(k).to_pylist() for k in names.split()))
def policies(x,p):
 levels={a:l for a,l in cols(p/'levels.parquet','act_id level') if l in x['levels']}
 t={}
 for a,title,l,f,url in cols(p/'acts.parquet','act_id title language corpus_path official_url'):
  if a not in levels:continue
  title=title or '';s=' '.join((a,title,f or ''));url=url or ''
  reject='tax' if tax.search(s) else 'restricted' if banned.search(url+' '+s) else 'personal' if private.search(s) else ''
  t[a]=(levels[a],lang(l),reject,title,url)
 return t

def emit(dst,meta,pr,a,k,i,j,score,reason,t,unit,level,l,url,title):
 assert 0<=i<j<=len(t) and 0<=score<=100,(k,i,j,score,len(t))
 left=max(0,i-150);end=min(j,i+400)
 flag=dict(cc=meta['cc'],unit=unit,part=meta['part'],act=a,prov=pr,level=level,lang=l,url=url,k=k,a=i,b=j,score=score,why=reason,words=t[i:end],evidence=t[left:end+150],position=i-left,truncated=j>i+400,title=title[:180],sha=hashlib.blake2s(t.encode(),digest_size=12).hexdigest())
 print(json.dumps(flag,ensure_ascii=False),file=dst)

def eligible(k,l):return checks[k]['langs']=='*' or l in checks[k]['langs']

def scan(x,dst):
 p=Path('data')/x['path'];start=time.time();u=x['unit'];cc=x['cc']
 if banned.search(x['path']) or '..' in str(p) or any((q/'SEALED.md').exists() for q in [p,*p.parents]):raise ValueError('restricted')
 sig=stamp(p);table=policies(x,p);headings={};counts=C();candidates=C();hits=C();fault=C();example={}
 use={k for l in {z[1] for z in table.values()} for k in checks if eligible(k,l)}
 groups={}
 for k in use:groups.setdefault(checks[k]['gate'],set()).add(k)
 for b in pq.ParquetFile(p/'provisions.parquet').iter_batches(columns=['act_id','prov_id','text'],batch_size=80 if x["bytes"]>10**9 else 8192,use_threads=False):
  while os.getloadavg()[0]>=88:time.sleep(12)
  ids=b.column('act_id').to_pylist();idx=[];langs=set()
  nonempty=pc.fill_null(pc.match_substring_regex(b.column("text"),pattern=r"\S"),False).to_pylist()
  for i,a in enumerate(ids):
   if a not in table:continue
   lv,l,r,_,_=table[a];r=r or ("" if nonempty[i] else "empty");counts[(lv,l,r)]+=1
   if not r:idx.append(i);langs.add(l)
  if not idx:continue
  text=b.column('text');text=pc.take(text,pa.array(idx)) if len(idx)!=len(ids) else text
  todo={}
  if 'it' in langs and 'nc-06' in checks:
   for n in pc.indices_nonzero(pc.ends_with(b.column('prov_id'),'#pre')).to_pylist():
    if ids[n] in table and not table[ids[n]][2]:headings[ids[n]]=(b.column('text')[n].as_py() or '')[:140]
  for gate,ks in groups.items():
   if not any(eligible(k,l) for l in langs for k in ks):continue
   mask=pc.match_substring_regex(text,pattern=gate)
   for n in pc.indices_nonzero(mask).to_pylist():
    l=table[ids[idx[n]]][1]
    for k in ks:
     if eligible(k,l):todo.setdefault(n,set()).add(k)
  for n,which in todo.items():
   i=idx[n];a=ids[i];pr=b.column('prov_id')[i].as_py();lv,l,_,title,url=table[a];t=text[n].as_py()
   candidates.update(which)
   for mod,keys in mods:
    active=keys & which
    if not active:continue
    try:
     for k,s,e,score,why in mod.scan(t,l,lv,pr,a,cc=cc,title=headings.get(a,title) if "nc-06" in active and "#sig" in pr else title,enabled=active):
      assert k in active,(k,active)
      emit(dst,x,pr,a,k,s,e,score,why,t,u,lv,l,url,title);hits[k]+=1
    except Exception:
     fault.update(active)
     if not example.get(mod.__name__):example[mod.__name__]=(pr,traceback.format_exc()[-500:])
 assert stamp(p)==sig, "changed while open"
 seen=C()
 for (lv,l,r),n in counts.items():seen[lv]+=n
 return dict(unit=u,part=x['part'],cc=cc,sig=sig,old=x['sig'],counts=[[*k,v] for k,v in counts.items()],diff=seen!=C(x['levels']),elapsed=round(time.time()-start,2),candidates=candidates,hits=hits,fault=fault,example=example)
def shard(args):
 name,units=args;f=out/name
 if f.with_suffix('.json').exists() and f.with_suffix('.gz').exists():return (name,'cached')
 rows=[];t=time.time();h=C()
 with gzip.open(str(f)+'.tmp','wt',compresslevel=2) as dst:
  for x in units:
   try:r=scan(x,dst)
   except Exception:r=dict(part=x['part'],unit=x['unit'],err=traceback.format_exc()[-500:])
   h.update(r.get('hits',{}));rows.append(r)
 os.replace(str(f)+'.tmp',str(f)+'.gz');f.with_suffix('.new').write_text(json.dumps(rows));os.replace(f.with_suffix('.new'),f.with_suffix('.json'))
 return name,len(units),sum(sum(a[-1] for a in r.get('counts',[])) for r in rows),sum(bool(r.get('err') or r.get('fault')) for r in rows),sum(h.values()),round(time.time()-t,2)

def batches(rows,mb):
 pack=[];size=0
 for x in rows:
  pack.append(x);size+=x['bytes']
  if size>mb*10**6 or len(pack)>400:yield pack;pack=[];size=0
 if pack:yield pack

if __name__=='__main__':
 where,mode,njobs,names,*exclude=sys.argv[1:];out=Path(where);out.mkdir(exist_ok=True)
 mods=[];checks={};versions={}
 for name in names.split(','):
  m=importlib.import_module(name);versions[name]=m.VERSION
  keys=set(m.CHECKS)-set(exclude);assert not keys & checks.keys()
  checks.update({k:m.CHECKS[k] for k in keys});mods.append((m,keys))
 for c in checks.values():pc.match_substring_regex(pa.array(['x']),pattern=c['gate'])
 rows=json.load(open('manifest.json'))['units'];pilot=set(p.rsplit('/',1)[0] for p in Path('pilot.files').read_text().splitlines());
 if mode=='mini': rows=[x for x in rows if x['path'] in pilot and x['bytes']<2000000][:120]
 if mode=='pilot':rows=sorted([x for x in rows if x['path'] in pilot],key=lambda x:-x['bytes'])
 if mode=='remain':rows=[x for x in rows if x['path'] not in pilot]
 if mode in ['all','remain']:
  rows=sorted(rows,key=lambda x:(x['part']!='intl',x['rank'],x['path'] in pilot))
 tasks=[('s%04d'%i,x) for i,x in enumerate(batches(rows,120 if mode=='pilot' else 275))]
 hashes={str(f):hashlib.sha256(f.read_bytes()).hexdigest() for f in [Path(k+'.py') for k in list(versions)+['joint']]+[Path('scope.re'),Path('manifest.json'),Path('pilot.files'),*Path('.').glob('refs_keys.json.gz'),*Path('.').glob('cross_pt.json.gz')]}
 spec=json.dumps(dict(versions=versions,checks=checks,hashes=hashes,mode=mode,n=len(rows),shards=len(tasks)),sort_keys=True)
 meta=out/'contract.json'
 if meta.exists():assert meta.read_text()==spec
 else:meta.write_text(spec)
 print('start',time.ctime(),versions,len(checks),len(tasks),len(rows),flush=True)
 assert 1<=int(njobs)<=7
 with Pool(int(njobs)) as pool:
  for r in pool.imap_unordered(shard,tasks):
   print(*r,flush=True)
   if os.getenv('DEST'):
    while os.getloadavg()[0]>=88:time.sleep(12)
    cp=subprocess.run(['rsync','-at','--timeout=90','--rsync-path=nice -n12 rsync',meta,out/(r[0]+'.gz'),out/(r[0]+'.json'),os.environ['DEST']+where+'/'])
    if cp.returncode:print(r[0],'copy failed',flush=True)
 print('end',time.ctime(),flush=True)
