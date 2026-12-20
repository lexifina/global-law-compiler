"""Check the returned bytes; do not expand, load or execute the archive."""
import tarfile, pathlib,hashlib
from check import check,need
sha=lambda b:hashlib.sha256(b).hexdigest()
p=pathlib.Path
entries={path:h for h,path in (s.split('  ') for s in p('products.sha256').read_text().splitlines())}
need(sha(p('out.tsv').read_bytes())==entries.pop('out.tsv'),'output')
with tarfile.open('saved.tar.gz','r:gz') as f:
 for m in f:
  need(m.isreg() and m.size<2000000 and sha(f.extractfile(m).read())==entries.pop(m.name),'archive')
need(not entries,'missing')
check()
print('checked 5 archived products plus out.tsv')
