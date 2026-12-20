"""Joint v1 changed-unit *quarantine* runner for trusted, immutable staged inputs.
Standalone only; see JOINT_DAILY.md. No release, linked invalidations or schedule.
"""
import argparse, collections, gzip, hashlib, importlib.util, json, os, re, shutil, sys, tempfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
CONTRACT='e46305c701e7ee0b0b434eb3d555d71403a990c488f891398c689f6bf4573749'
FILES={'acts.parquet','levels.parquet','META.json','provisions.parquet'}
LEVELS={'local','acts','secondary','subnational','international','constitution','mixed'}
BLOCK=re.compile(r'(?i)sealed|[a-z]*lii\.(?:org|edu|ca|aust)|austlii|nzlii|paclii|bailii|saflii|canlii|worldlii|commonlii|hklii|\.lii\.|bcn\.cl|leychile|ris\.bka|coe[-]ecthr|echr\.coe')

def need(ok,why):
 if not ok:raise ValueError(why)

def unique(pairs):
 d=dict(pairs);need(len(d)==len(pairs),'duplicate key');return d

def path(p):
 p=Path(p);need('..' not in p.parts and not BLOCK.search(str(p)),'restricted path')
 p=p.absolute()
 for q in [*reversed(p.parents),p]:
  need(not q.is_symlink(),'symlink')
  if q.is_dir():need(not os.path.lexists(q/'SEALED.md'),'sealed')
 return p

def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(2**20),b''):h.update(b)
 return h.hexdigest()

def config():
 d=HERE/'joint';s=d/'broadSrc';contract=(d/'broadout'/'contract.json').read_bytes()
 need(hashlib.sha256(contract).hexdigest()==CONTRACT,'contract')
 c=json.loads(contract)
 for f,v in c['hashes'].items():
  if f not in ('manifest.json','pilot.files'):need(digest(s/f)==v,'scanner inputs')
 return hashlib.sha256(Path(__file__).read_bytes()+contract).hexdigest(),s,c

def boot(s,c):
 def load(f):
  spec=importlib.util.spec_from_file_location('daily_'+f,s/(f+'.py'))
  m=importlib.util.module_from_spec(spec);exec(compile((s/(f+'.py')).read_bytes(),spec.origin,'exec'),m.__dict__);return m
 old=Path.cwd();os.chdir(s)
 try:
  j=load('joint');j.mods=[];j.checks={};scope=set(c['checks'])-{'nc-03'}
  for mod in c['versions']:
   m=load(mod);keys=scope.intersection(m.CHECKS)
   need(not keys.intersection(j.checks),'overlap');j.mods.append((m,keys))
   j.checks.update({k:m.CHECKS[k] for k in keys})
  need(j.checks.keys()==scope and all(j.checks[k]==c['checks'][k] for k in scope),'registry')
  return j
 finally:os.chdir(old)

def approve(data,rows):
 need(type(rows)==list and rows,'changed units required')
 seen=set();dirs=set()
 for r in rows:
  need(type(r)==dict and set(r)=={'part','unit','cc','path','levels','approved','hashes'} and r['approved'] is True,'approval')
  for k in ('part','unit','cc','path'):
   v=r[k];need(type(v)==str and 0<len(v)<=1024 and not BLOCK.search(v) and '..' not in v,'identifier')
  p=Path(r['path']);need(not p.is_absolute() and len(p.parts)>0 and str(p)==r['path'],'relative path')
  key=r['part'],r['unit'];need(key not in seen and p not in dirs,'duplicate');seen.add(key);dirs.add(p)
  l=r['levels'];need(type(l)==dict and l and l.keys()<=LEVELS and all(type(n)==int and n>0 for n in l.values()),'levels')
  h=r['hashes'];need(type(h)==dict and h.keys()==FILES and all(type(v)==str and re.fullmatch('[a-f0-9]{64}',v) for v in h.values()),'hashes')
  d=path(data/p);need({f.name for f in d.iterdir()}==FILES,'unknown file')
  for f in FILES:need(path(d/f).is_file(),'missing file')

def confirm(d,r):
 for name in sorted(FILES):need(digest(path(d/name))==r['hashes'][name],'source hash')

def runone(j,data,r,f):
 d=data/r['path'];confirm(d,r)
 # No partial units, duplicate act metadata, silent row drops or unexpected scope.
 labels={};known=set()
 for a,l in j.cols(d/'levels.parquet','act_id level'):
  need(a and a not in labels and l in r['levels'],'act level');labels[a]=l
 for a,title,src,url in j.cols(d/'acts.parquet','act_id title corpus_path official_url'):
  need(a in labels and a not in known and not BLOCK.search(' '.join((a,title or '',src or '',url or ''))),'act approval');known.add(a)
 need(len(known)==len(labels),'act inventory')
 p=d/'provisions.parquet';need(j.pq.ParquetFile(p).metadata.num_rows==sum(r['levels'].values()),'total')
 x=dict(r,path=str(d),bytes=p.stat().st_size,sig=j.stamp(d))
 with gzip.open(f,'wt',compresslevel=2) as dst:res=j.scan(x,dst)
 need(not res['diff'] and not res['fault'] and res['sig']==x['sig'],'scan integrity')
 h=collections.Counter()
 with gzip.open(f,'rt') as src:
  for line in src:
   z=json.loads(line);need(all(z[k]==r[k] for k in ('part','unit','cc')) and z['act'] in known and z['k'] in j.checks and 0<=z['a']<z['b'],'flag')
   h[z['k']]+=1
 need(h==res['hits'],'hit integrity')
 return dict(res,hashes=r['hashes'],path=r['path'],levels=r['levels'],file=f.name,sha256=digest(f))

def main():
 os.umask(0o077);sys.dont_write_bytecode=True
 need(__debug__,'assertions required')
 a=argparse.ArgumentParser()
 for k in ['plan','data','out']:a.add_argument('--'+k,required=True)
 o=a.parse_args();plan=path(o.plan);data=path(o.data);out=path(o.out)
 need(data.is_dir() and out.parent.is_dir() and not out.exists() and data not in out.parents,'destination')
 plan_hash=digest(plan);rows=json.loads(plan.read_bytes(),object_pairs_hook=unique)
 approve(data,rows);cfg,s,c=config();j=boot(s,c)
 tmp=Path(tempfile.mkdtemp(dir=out.parent,prefix='.pending-'))
 try:
  results=[runone(j,data,r,tmp/('%07d.jsonl.gz'%i)) for i,r in enumerate(rows)]
  receipt=dict(config=cfg,plan_sha256=plan_hash,receipts=results,contract=CONTRACT,active=sorted(j.checks),quarantine=True,version=1)
  dst=tmp/'receipt.json';dst.write_text(json.dumps(receipt,sort_keys=True))
  need(json.loads(dst.read_bytes())==receipt,'receipt')
  approve(data,rows)
  for r in results:
   confirm(data/r['path'],r);need(digest(tmp/r['file'])==r['sha256'],'output')
  need(plan_hash==digest(plan) and cfg==config()[0] and not out.exists(),'stale')
  tmp.rename(out)
 finally:
  if tmp.exists():shutil.rmtree(tmp)
 print('QUARANTINE',len(rows),cfg,digest(out/'receipt.json'))

if __name__=='__main__':main()
