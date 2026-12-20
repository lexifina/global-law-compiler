from pathlib import Path
import hashlib,json,re,sys
H=lambda b:hashlib.sha256(b).hexdigest()
assert H(Path('../../formal/single.py').read_bytes())=='b1aa4b719328bd93d5fc30aed3abc2098d2aa33ffe4d107d70a5f27f0446a2d8'
out={}
for src in ('smt','additional'):
 for e in map(json.loads,open('../register/'+src+'.jsonl')):
  f=e['file'];assert re.fullmatch(r'formal-wave/wlform-(?:z3|nation|intl)/(?:ev/)?[A-Za-z0-9_]+\.smt2',f),f
  b=Path('../../'+f).read_bytes();assert H(b)==e['sha'];s=b.decode()
  block='\n'.join(re.findall(r'^\(declare.*$',s,re.M)) if src=='smt' else s.partition('(push)')[0] if '(push)'in s else ''
  out[f]=dict(sha=H(b),decl=block)
if sys.argv[1:]==['write']:
 p=Path('declarations6.json');p.open('x').write(json.dumps(out,sort_keys=True))
else:assert out==json.load(open('declarations6.json'))
print(len(out),len(set(v['decl'] for v in out.values())),max(len(v['decl']) for v in out.values()))
