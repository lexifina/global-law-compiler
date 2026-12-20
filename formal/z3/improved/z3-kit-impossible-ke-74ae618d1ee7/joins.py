"""KE. Could a wrong join retain all answers?
Each named program may be rendered in several orders. Try each *observed*
order+feature once within the same table. Compare prefix sets independently
of position, with both positive and negative controls. For tick programs try
all replacements of the range by an equal byte pattern in its recorded slice.
Never interpret matching bytes or names as a legal reading.
"""
from pathlib import Path
from hashlib import sha256
import json,collections as C,gzip
assert __debug__
H=lambda b:sha256(b).hexdigest()
load=lambda k:list(map(json.loads,open(k+'.jsonl')))
R={r['id']:r for r in json.load(gzip.open('sources.json.gz'))['rows']}
L={l['id']:l for l in load('register')};assert set(R)==set(L)
counts=C.Counter();out={}

def options(x):return x['feature'],x['k'],tuple(x['order'])
def table(x,group):
 i=x['id'];f,n,a=options(x);members=set(a[:n]);pins={x['original'],x['twin'],*x['worked']}
 for key in pins:assert key in a
 answers=[]
 for g,m,b in sorted(set(map(options,group))):
  assert sorted(a)==sorted(b);new=set(b[:m]);delta=members^new
  # Evaluate the donor predicate on each REBOUND identity, including the worked pins.
  check=lambda key:(b.index(key)<m)!=(a.index(key)<n)
  assert {k for k in a if check(k)}==delta
  if g==f:
   assert not delta
   kind='identity' if a==b else 'same_feature_reorder'
  else:
   kind='wrong_feature'
   counts['wrong_same_members']+=not delta
   counts['wrong_same_pins']+=not (pins&delta)
   counts['wrong_same_original']+=not check(x['original'])
   counts['wrong_same_program']+=(n==m and b.index(x['original'])==a.index(x['original']))
  counts[kind]+=1
  answers.append(dict(kind=kind,feature=g,k=m,order=b,changed=sorted(delta),pins_changed=sorted(pins&delta),
    slot_moved=b.index(x['original'])!=a.index(x['original']),original_changed=check(x['original'])))
 assert sum(y['kind']=='identity' for y in answers)==1
 return answers

def ticks(i):
 d=L[i];loc=d['source'];probe=d['lexical'];body=(Path('/data/lint')/loc['file']).read_bytes();assert H(body)==loc['sha']
 answers=[]
 for p in probe['candidates']:
  lo,hi=p['line'];a,b=p['span'];assert loc['span'][0]<=lo<=a<b<=hi<=loc['span'][1]
  assert H(body[lo:hi])==p['line_sha'] and H(body[a:b])==probe['token_sha']
  x,y=map(int,body[a:b].split(b' to '));r=R[i];assert r['rules']['rows']==[[x,r['domain'][1]],[0,y]]
  same=p['span']==probe['selected']['span'];assert same==(p['line_sha']==probe['selected']['line_sha'])
  counts['tick_control' if same else 'tick_wrong_line']+=1
  answers.append(dict(kind='same_line' if same else 'wrong_line',span=p['span'],same_token=True,same_program=True))
 assert sum(a['kind']=='same_line' for a in answers)==1
 return answers

for t in load('addresses'):
 for x in t['rows']:
  assert x['id'] not in out;out[x['id']]=table(x,t['rows'])
for i,r in R.items():
 if r['unit']!='table row':
  if L[i]['status']=='packet only':out[i]=None;counts['no_tick_address']+=1
  else:out[i]=ticks(i)
 print(json.dumps(dict(id=i,attempts=out[i]),sort_keys=True,separators=(',',':')))
assert set(out)==set(R)
import sys
print('joins',dict(counts),file=sys.stderr)
