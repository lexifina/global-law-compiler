"""Frozen, narrow extraction: used only on bytes from SNAPSHOT.sha256."""
import hashlib,os,re,sys,shutil
from pathlib import Path as P
H=lambda b:hashlib.sha256(b).hexdigest()
def need(p,msg):
 if not p:raise ValueError(msg)
root='b441838bfcad063ae8b674940277969b4bc4ecd15156d1e1438db2751e60dcfe'
base=P('..'); original=(base/'SNAPSHOT.sha256').is_file()
manifest=(base/'SNAPSHOT.sha256' if original else base/'bound/root.sha256').read_bytes()
need(H(manifest)==root,'base release')
pins={s[66:]:s[:64] for s in manifest.decode().splitlines()}
def take(name):
 path=base/(name if original else name.removeprefix('src/').removeprefix('generated/'))
 data=path.read_bytes();need(H(data)==pins[name],name)
 return data
kit=P('../release').resolve()
def tree():
 h=hashlib.sha256(); n=0
 for base,dirs,files in os.walk(kit,followlinks=True):
  dirs.sort()
  for f in sorted(files):
   p=P(base)/f;n+=1
   with p.open('rb') as b:d=hashlib.file_digest(b,'sha256').hexdigest()
   h.update((d+'  '+str(p.relative_to(kit))+'\n').encode())
 return f'{h.hexdigest()}  kit-{n}-files\n'
d=tree(); need(d=='b9bd52494744880e7d99b2744b7da5225bebe45a55d07b6448b163ad580ed927  kit-12767-files\n','kit changed'); print(d,end='')
stage=P('stage'); stage.mkdir(exist_ok=False)
for k in ('old/Juris','new','tool'): (stage/k).mkdir(parents=True)
roots={};theorems=set(); nfiles=0
for path in sorted(pins):
 if path.startswith('prior/') and path.endswith('.lean'):
  raw=take(path); (stage/'old'/path[6:]).write_bytes(raw); nfiles+=1
  unit=path[6:-5].replace('/','.')
  blocks=re.findall(r'(?m)^(theorem|def|structure|abbrev|inductive|instance) (\S+)',raw.decode())
  for cmd,n in blocks:
   if n=='main':continue
   if cmd=='instance':n='instDecidableLeap'
   n=('' if unit=='Replay' else 'Juris.')+n
   need(n not in roots,n); roots[n]=(cmd,unit)
   if cmd=='theorem':theorems.add(n)
need(nfiles==13 and len(theorems)==88,'prior coverage')
review=take('generated/Review.lean').decode()
need(set(re.findall(r'(?m)^#assert_statement (\S+)$',review))==theorems,'theorem selection')
for prefix,names in [('generated','Sequence Civil Cells Library GeneralTheorems Certificates CertificateTheorems'),('src','Page Numbering Bounds Calendar Week Main Audit Packets ClaimTheorems DispatchTheorems')]:
 for n in names.split():
  (stage/'new'/(n+'.lean')).write_bytes(take(f'{prefix}/{n}.lean'))
(stage/'names.tsv').write_text(''.join(f'{n}\t{cmd}\t{unit}\n' for n,(cmd,unit) in sorted(roots.items())))
print('prior',nfiles,'statements',len(theorems),'all roots',len(roots))
