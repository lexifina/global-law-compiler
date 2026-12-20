"""Create a compatible loader patch, leaving full-scan binary and benchmark dependencies alone."""
from pathlib import Path
p=Path('detect').read_text()
def replace(a,b):
 global p
 assert p.count(a)==1,a
 p=p.replace(a,b)
replace("inputs=['detect'","inputs=[Path(__file__).name")
replace("if d['version']==version and d['cc']==c and d['levels']==x['levels']:","if d['version']==version and d['cc']==c and d['levels']==x['levels'] and d.get('path')==x['path']:")
replace('old=set(iter(lambda:f.read(16),b\'\'))',"old=C.Counter(iter(lambda:f.read(16),b''))")
replace(' act={} if args.tree', '''  # Copies with identical fingerprints had identical outputs; keep one set per key.
  for key,items in cached.items():
   nold=old[key]
   if nold>1:
    size,rem=divmod(len(items),nold);assert rem==0
    if not all(y==items[i%size] for i,y in enumerate(items)):
     del old[key];continue
    cached[key]=items[:size]
 act={} if args.tree''')
replace("if not args.tree and sig(p)!=stats:raise ValueError('changed during run')", "if (uid((p.stat().st_size,p.stat().st_mtime_ns)) if args.tree else sig(p))!=stats:raise ValueError('changed during run')")
replace("def busy():return os.getenv('GLC')", "def busy():return (os.getenv('GLC') or socket.gethostname()=='ip-172-31-38-224')")
# Include gate binary in version; limit location selectors to relative safe paths on plans.
replace("'gate.cpp','common.py'", "'gate.cpp','gate.so','common.py'")
replace(" for x in xs:\n  for k", " for x in xs:\n  if args.plan and not (Path(args.data)/x['path']).resolve().is_relative_to(Path(args.data).resolve()):raise ValueError('path')\n  for k")
replace('if args.registry:print(json.dumps(dict(release=version,registry=r.registry)));raise SystemExit', '''if args.registry:
  out=dict(release=version,registry=r.registry)
  for name,txt in [('other','Missing words by comparison'),('gap','Missing words in parallel clauses')]:out['registry'][name]={**out['registry'][name], 'name':txt, 'type':'Wording'}
  print(json.dumps(out));raise SystemExit''')
compile(p,'detect-next','exec');f=Path('detect-next.new');f.write_text(p);f.chmod(0o755);f.replace('detect-next')
