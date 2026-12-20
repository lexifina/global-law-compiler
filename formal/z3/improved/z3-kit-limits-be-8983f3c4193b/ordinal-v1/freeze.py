# generate mutations by exact byte addresses
from pathlib import Path as P
import sys,hashlib,json,gzip,itertools,subprocess as sp,secrets
assert __debug__
def H(b):return hashlib.sha256(b).hexdigest()
def line(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).encode()+b'\n'
def save(n,b):
 p=P(n)
 if p.exists():assert p.read_bytes()==b,n
 else:
  assert sys.argv[1:]==['freeze']
  with p.open('xb') as f:f.write(b)
assert H(P('protocol.sha').read_bytes())=='68d73c113e249305651c1a860bcc8245739096edf792428c81379be6116bc763'
sp.run(['sha256sum','--quiet','-c','protocol.sha'],check=True)
if not P('seed').exists():save('seed',secrets.token_bytes(32))
seed=P('seed').read_bytes()
rows=[json.loads(x) for x in gzip.open('../positions.jsonl.gz')];rows=[r for r in rows if r['state']!='unlocated']
assert len(rows)==len({r['article'] for r in rows})==72
cases={};labels={}
def generate(d):
 raw=(P('/data/lint')/d['file']).read_bytes();assert H(raw)==d['sha']
 t=d['tokens'];j=d['index'];s=[x['lexeme'].encode() for x in t]
 for i,y in enumerate(t):assert s[i]==raw[y['start']:y['end']] and H(s[i])==y['sha']
 def put(name,edits=None,prefix=b''):
  edits=edits or {};z=raw
  for k in sorted(edits,reverse=True):
   assert edits[k]!=s[k] and edits[k].isdigit()
   z=z[:t[k]['start']]+edits[k]+z[t[k]['end']:]
  z=prefix+z
  key=H(seed+line([r['id'],side,name]));assert key not in cases
  cases[key]=line([key,raw.decode(),z.decode(),j]);labels[key]=[r['id'],side,part,name,sorted(edits),H(z)]
 put('same');put('leading_blank',prefix=b' ')
 def bump(k):return s[k][:-1]+str((int(s[k][-1:])+1)%10).encode()
 put('selected',{j:bump(j)});put('zero_prefix',{j:b'0'+s[j]})
 other=[k for k in range(len(t)) if k!=j]
 if other:put('offsite',{other[-1]:bump(other[-1])})
 for k,l in itertools.combinations(other,2):
  if s[k]!=s[l]:put('swap',{k:s[l],l:s[k]});break
for i,r in enumerate(sorted(rows,key=lambda r:H(r['article'].encode()))):
 part='discovery' if i<36 else 'confirmation'
 for side in ('left','right'):generate(r[side])
deck=b''.join(cases[k] for k in sorted(cases));save('deck.sha',line(H(deck)))
answer=b''.join(line([k,*labels[k]]) for k in sorted(labels));save('key.sha',line(H(answer)))
for name in ['spot','stream']:
 p=sp.run([sys.executable,'-IB',name+'.py'],input=deck,capture_output=True,timeout=10,check=True)
 assert not p.stderr and [json.loads(l)[0] for l in p.stdout.splitlines()]==sorted(cases)
 save(name+'.gz',gzip.compress(p.stdout,mtime=0))
if sys.argv[1:]==['reveal']:sys.stdout.buffer.write(answer)
else:print(len(labels),'predictions per reviewer, deck SHA',H(deck))
