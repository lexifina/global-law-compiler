from roll import *
import subprocess,os,time,gzip,sys
A=json.load(open(R/'r37.json'));files=collections.defaultdict(list)
for x in A:files[x['path']].append(x)
order='Sequence Civil Cells Numbering Bounds Calendar Week Page Library GeneralTheorems Certificates CertificateTheorems ClaimTheorems Main Packets DispatchTheorems PrintTests'.split()
for f in files:assert h(P(f))==files[f][0]['sha'],f
base=P('formal/lawspec');spec=[next(base.glob('*/'+n+'.lean')) for n in order];assert all(f.parent.name in ('generated','src')for f in spec)
G={}
for f in files:
 if '/lawspec/' in f or '/extra/' in f:continue
 G[f.replace('/','_').removesuffix('.lean')]=[P(f)]
G['lawspec']=spec

def compile38(s,stem,seconds=115):
 w=R/('Probe38'+stem+'.lean');w.write_text(s)
 z=time.monotonic();p=subprocess.run([os.path.expanduser('~/.elan/bin/lean'),'+leanprover/lean4:v4.35.0','-j1','-DmaxErrors=6000',str(w)],capture_output=True,text=True,timeout=seconds);t=round(time.monotonic()-z,3)
 log=p.stdout+p.stderr
 with gzip.open(R/(stem+'.38.gz'),'wt')as f:f.write(log)
 return w,p.returncode,log,t

def one(ff,transform):
 s='import SealNext\n'+('import Std\n' if ff==spec else '')
 for p in ff:
  t=p.read_text();after=collections.defaultdict(list);lines=t.splitlines()
  if ff==spec:s+="section\n"
  for a in files[str(p)]:
   m=a['line']-1;n=m+len(a['chunk'].splitlines());assert '\n'.join(lines[m:n]).rstrip()==a['chunk'],(a['id'],n)
   if a['name'] in ('compile','forest'):n=lines.index('end',n)+1
   after[n].append(a)
  for n,l in enumerate(lines,1):
   if ff==spec and l.startswith('import '):continue
   if not l.startswith(('#print ','#eval ','#check ')):s+=l+'\n'
   if n in after:s+=transform(after[n],s)
  if ff==spec:s+="end\n"
 return s

def clean(key):
 ff=G[key];xs=[x for f in ff for x in files[str(f)]];s=one(ff,lambda ys,pre:''.join('#probe '+x['name']+'\n#print axioms '+x['name']+'\n'for x in ys));w,rc,log,t=compile38(s,key)
 print(key,len(xs),rc,len(re.findall(r'^DEPS ',log,re.M)),t,next((l[:160]for l in log.splitlines() if 'error:'in l),''),flush=True)
 if rc:return
 full=re.findall('^DEPS (\\S+) (.+)',log,re.M);assert len(xs)==len(full)
 info=[]
 for a,(n,d)in zip(xs,full):
  assert n==a['name']or n.endswith('.'+a['name']),(n,a['name'])
  hyp=re.findall('^HYP '+re.escape(n)+' (\\S+) (true|false)',log,re.M);ax=next(l for l in log.splitlines() if "'"+n+"'"in l and 'axiom'in l)
  assert not any(k in ax for k in ('sorry','native','trust','ofReduce'))
  info.append(dict(id=a['id'],full=n,dependencies=d.split(','),premises=hyp,axioms=ax))
 (R/(key+'.38.json')).write_text(json.dumps(dict(file=str(w),hash=h(w),sources={str(f):h(f)for f in ff},rc=rc,time=t,info=info),ensure_ascii=False))

if __name__=='__main__':
 for key in sys.argv[1:] or ['lawspec']+list(G)[:-1]:clean(key)
