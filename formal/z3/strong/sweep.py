"""Private p2 per-collection reducer cache. Cache projections, not driver outputs.
No authority to release data or admit a candidate. One writer under the readback lock.
"""
import sys,json,gzip,hmac,hashlib,re,datetime,os,time
from pathlib import Path
from collections import Counter,defaultdict
import pyarrow as pa,pyarrow.parquet as pq
import readcache as rc, extcheck as ext
from readcache import require

NAME=re.compile('[0-9a-f]{28}-[0-9a-f]{12}')
def sha(msg):return hashlib.sha256(msg).hexdigest()
def filehash(f):
 require(f.is_file() and not f.is_symlink())
 with f.open('rb') as inp:return hashlib.file_digest(inp,'sha256').digest()
def version():
 files=['sweep.py','count.py','cert.py','extcheck.py','readcache.py','strong.py']
 return sha((sys.version+'\0'+pa.__version__).encode()+b''.join(filehash(Path(f)) for f in files))
def token(ver,section,raw,f):
 return sha((ver+'\0'+section+'\0'+sha(raw)).encode()+filehash(f))
def pack(key,ident,rec):
 msg=gzip.compress(json.dumps([ident,rec],separators=(',',':')).encode(),compresslevel=2,mtime=0)
 return hmac.digest(key,b'collection\0'+msg,'sha256')+msg
def unpack(key,ident,data):
 mac,msg=data[:32],data[32:];require(hmac.compare_digest(mac,hmac.digest(key,b'collection\0'+msg,'sha256')))
 tok,rec=json.loads(gzip.decompress(msg));require(ident==tok);return rec

def reduce_file(root,v,f):
 typed=set();asked=set();trees=set();keys=[];missing=Counter();unknown=Counter();todo=Counter();projected=Counter();counts=Counter();ops=Counter()
 for b in pq.ParquetFile(f).iter_batches(use_threads=False):
  for r in b.to_pylist():
   a=r['act'];k=r['kind'];op=r['op'];st=r['status']
   if k=='rule':
    typed.add((a,op))
    if st=='tree':trees.add((a,op))
    continue
   if k=='join':continue
   q=json.loads(r['payload']);ans=q['answer']
   require(k==q['kind'] and op==q['op'] and st==q['status']==ans['status'] and st in ('candidate','clear','unknown'))
   counts['kind_'+k]+=1;ops[op]+=1
   if st=='unknown':unknown[root+':'+op+':'+sha(ans['words'].encode())[:8]]+=1
   if st=='clear' and (not ans.get('nonempty') or not ans.get('control')):missing[root+':'+op]+=1
   h=sha(json.dumps((v['path'],a,k,op,q['args'],q['links']),sort_keys=True,separators=(',',':')).encode())
   keys.append([h,k,st]);read=False
   for link in q['links']:asked.add(tuple(link[:2]) if root=='linked' else (a,link[0]))
   for mode,gen in (('direct',ext.check),('replay',ext.emit)):
    for tag,line,expected in gen(q):
     if type(line)==list:line=' '.join(map(str,line))
     todo[mode,line,tag,op,int(expected)]+=1
     if tag=='base':read=True
   projected['base projected' if read else 'base skipped']+=1
 m=v['counts'];require(len(asked)==m.get('asked_provisions',0));require(counts==Counter({k:n for k,n in m.items() if k.startswith('kind_')}))
 return dict(typed=list(typed),asked=list(asked),trees=list(trees),keys=keys,missing=missing,unknown=unknown,ops=ops,projected=projected,todo=[[*k,n] for k,n in todo.items()])

def read(root,p,key,ver,meter):
 require(not p.is_symlink() and not p.parent.is_symlink());raw=p.read_bytes();v=json.loads(raw)
 if v.get('release')!='p2':return None,None
 m=v['counts'];rec=None
 if m.get('typed') or m.get('kind_F') or m.get('asked_provisions'):
  f=p.parent/'rules.parquet';ident=token(ver,root,raw,f);dest=rc.local/('p2-'+ident)
  if dest.exists():
   require(not dest.is_symlink());rec=unpack(key,ident,dest.read_bytes());meter['hits']+=1
  else:
   rec=reduce_file(root,v,f);require(raw==p.read_bytes() and token(ver,root,raw,f)==ident)
   msg=pack(key,ident,rec);rc.commit(dest,msg);meter['fresh']+=1
 return v,rec

def scan(roots,key,ver):
 require(len(set(roots))==len(roots) and 'ukrun' not in roots and all(Path(root).is_dir() for root in roots))
 meta={};countries=set();asked=set();typed=set();trees=set();seen={};todo=defaultdict(Counter)
 kinds,signals,unique,repeats,dupes,missing,unknown,collections,operations,stats,meter=(Counter() for _ in range(11))
 for root in roots:
  for p in Path(root).glob('*/done.json'):
   if p.parent.name.endswith('.pending'):continue
   require(NAME.fullmatch(p.parent.name) is not None or root=='linked')
   v,rec=read(root,p,key,ver,meter)
   if v is None:continue
   path=v['path'];country=v['cc']
   if root!='linked':
    require(meta.setdefault(path,v['sig'])==v['sig']);collections[root]+=1
   kinds.update({k[-1]:n for k,n in v['counts'].items() if k.startswith('kind_')})
   if rec is None:continue
   for s,label in [(asked,'asked'),(typed,'typed'),(trees,'trees')]:s.update((path,a,k) for a,k in rec[label])
   operations.update(rec['ops']);missing.update(rec['missing']);unknown.update(rec['unknown']);stats.update(rec['projected'])
   for h,k,st in rec['keys']:
    digest=bytes.fromhex(h);signals[st]+=1;countries.add(country)
    if digest in seen:
     first,prev=seen[digest];require(prev==st);repeats[first+'>'+root]+=1;dupes[k]+=1
    else:seen[digest]=root,st;unique[st]+=1
   for mode,line,tag,op,b,n in rec['todo']:todo[mode,line][tag,op,b]+=n
 require(asked<=typed and sum(kinds.values())==sum(signals.values())==sum(operations.values())==sum(stats.values()))
 now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
 page=dict(t=now,job='strong-core',countries=len(countries),rules_typed=len(typed),questions=sum(kinds.values()),candidates=signals['candidate'],confirmed=0,refuted=0,by_kind=kinds,best=[],next='Partial screened p2 only; supersedes all pre-screen totals. Raw signals, not errors. Two items at manual intake, no admissions. Excludes UK rerun. Continue typed coverage and checks.',provisions_asked=len(asked),tree_asked=len(trees&asked),collections=collections,answers=signals,unique_questions=len(seen),unique_answers=unique,unique_by_kind=kinds-dupes,repeats=repeats,unknown_groups=unknown,control_missing=missing,operations=operations)
 return page,dict(todo),stats,meter

def run(roots):
 start=time.monotonic()
 with rc.lock() as key:
  ver=version();revision=rc.stamp();path=rc.local/revision
  values=rc.decode(key,revision,path.read_bytes()) if path.exists() else {};n=len(values)
  page,todo,stats,meter=scan(roots,key,ver)
  print('sweep',ver,dict(meter),'seconds',round(time.monotonic()-start,2),file=sys.stderr,flush=True)
  reports=[]
  for mode,cwd,driver in rc.DRIVERS:
   lines=[l for k,l in todo if k==mode];count=Counter();fresh=rc.fill(values,lines,mode,cwd,driver)
   for line in lines:
    for (tag,k,b),uses in todo[mode,line].items():
     require(str(b)==values[mode,line]);count[tag+':'+k]+=uses
   reports.append((mode,len(lines),'vectors',fresh,'new',sum(count.values()),dict(count)))
  require(ver==version() and rc.stamp()==revision)
  if n!=len(values):
   raw=rc.encode(key,revision,values);require(rc.decode(key,revision,raw)==values);rc.commit(path,raw)
  print(revision,dict(stats),file=sys.stderr)
  for report in reports:print(*report,file=sys.stderr)
  print(json.dumps(page))
if __name__=='__main__':run(sys.argv[1:])
