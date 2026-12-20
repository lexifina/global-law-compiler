import hashlib,tarfile,pathlib,json
H=lambda b:hashlib.sha256(b).hexdigest()
def require(b):
 if not b:raise ValueError('receipt')
P=pathlib.Path
expect={name:h for h,name in (s.split('  ') for s in P('results.sha256').read_text().splitlines())}
with tarfile.open('saved.tar.gz') as archive:
 for f in archive:
  require(f.isfile());key=f.name[6:] if f.name.startswith('bound/') else '../'+f.name
  require(H(archive.extractfile(f).read())==expect.pop(key))
require(set(expect)=={'in.tsv','out.tsv','usage.jsonl','edits.jsonl','summary.json'})
for name,h in expect.items():require(H(P(name).read_bytes())==h)
require(H(P('results.sha256').read_bytes())=='b3200ed67c207da3ca0d03f592a8cebb9d057a71ff3f66078396537567ff1d9f')
rows=[json.loads(l)['source'] for l in open('usage.jsonl')];print('31 archived, 5 plain; uses, files, keys:',len(rows),len(set(r['path'] for r in rows)),len(set(r['provision'] for r in rows)))
