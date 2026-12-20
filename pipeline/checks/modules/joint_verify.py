from pathlib import Path
import sys,json,gzip,hashlib
D=Path('modules/joint');tag=sys.argv[1];p=D/f'{tag}.sieve-plan.json';target=D/f'{tag}.sieve.json';spec=json.loads((p if p.exists() else target).read_text());bad=[]
for f,info in spec['files'].items():
 h=hashlib.sha256()
 with gzip.open(D/f,'rb') as stream:
  while b:=stream.read(512*1024):h.update(b)
 if info['post']!=h.hexdigest():bad.append(f)
print(len(spec['files']),'tested','post mismatches',len(bad),bad[:12]);assert not bad
if not target.exists():
 spec.update(live=True,check='post hashes verified against prior dry run');target.write_text(json.dumps(spec,sort_keys=True,indent=1))
