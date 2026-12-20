"""Policy universe for the canonical bridge. Only digests and numeric counts leave this pass."""
from pathlib import Path
import os,sys,time,gzip,json,hashlib,runpy,collections
R=Path(__file__).resolve().parent
os.chdir(R.parent/'broad');sys.path.insert(0,str(Path.cwd()));D=runpy.run_path('detect');pq=D['pq']
sha=lambda x:hashlib.sha256(x).hexdigest()
h=lambda x:hashlib.blake2b(x,digest_size=16).hexdigest()
version=sha((R/'frame.py').read_bytes()+D['version'].encode())
unit_id=lambda x:dict(national='n',nat2='2',sub='s',intl='i',local='l')[x['part']]+':'+x['unit']
def path(u,f):return h((u+'\0'+f).encode())
def emit(f,t):f.write(json.dumps(t,separators=(',',':'))+'\n')
def frame(b):
 D['ready']();start=time.process_time();plan=Path('../plans')/(b+'.json');pin=sha(plan.read_bytes());out=R/'frame';out.mkdir(exist_ok=True);done=out/(b+'.json')
 if done.exists():
  j=json.loads(done.read_bytes());assert j['version']==version and pin==j['pin'];return
 nr=ns=na=0;counts=collections.Counter()
 names=['rows','acts','units'];files=[gzip.open(out/(b+'.'+p+'.gz.tmp'),'wt',compresslevel=1) for p in names];rows,af,uf=files
 for x in json.loads(plan.read_bytes()):
  p=Path('../data')/x['path'];D['safe'](p);assert D['sig'](p)==x['sig'];cc=x['cc'];u=unit_id(x);a=D['acts'](p,x);A={k:v for k,v in a.items() if v[2]=='ok'};counts.update(k[2] for k in a.values());n=0;per=collections.Counter();nf=0
  # Use the same projections, provide file/hash/lang and denominators without storing source text.
  f=pq.ParquetFile(p/'provisions.parquet');col=['act_id','prov_id','file','text'];assert set(col)<=set(f.schema_arrow.names)
  for bt in f.iter_batches(columns=col,batch_size=4096,use_threads=False):
   D['ready']()
   for act,i,file,t in zip(*(bt.column(k).to_pylist() for k in col)):
    if act not in A or not t or len(t)>1500000:continue
    k,l,_,_=A[act];fp=h(('\0'.join([cc,k,l,act,i or '',t])).encode());n+=1;per[act]+=1
    if not file:continue
    nf+=1;emit(rows,[path(u,file),fp,h(t.encode()),len(t.encode())])
  receipt=Path('../main/results')/b/x['part']/x['unit']/'done.json';m=json.loads(receipt.read_bytes());assert m['sig']==D['sig'](p) and m['formal']['facts'].get('provision',0)==n,(u,n)
  emit(uf,[cc,u,x['sig'],len(A),len(per),n,nf,len(a)-len(A)])
  for act,(k,l,q,url) in A.items():emit(af,[u,h(act.encode()),k,l,per[act]])
  nr+=n;ns+=nf;na+=len(A)
 for k,f in zip(names,files):
  f.close();q=out/(b+'.'+k+'.gz');Path(str(q)+'.tmp').replace(q)
 j=dict(version=version,pin=pin,b=b,counts=counts,scanned=nr,file=ns,acts=na,cpu=time.process_time()-start);t=done.with_suffix('.tmp');t.write_text(json.dumps(j));t.replace(done);print(b,nr,ns,na,round(j['cpu'],2),flush=True)
if __name__=='__main__':
 assert path('n:aa','a')!=path('l:aa','a') and h(b'abc')=='cf4ab791c62b8d2b2109c90275287816'
 for b in sys.argv[1:]:frame(b)
