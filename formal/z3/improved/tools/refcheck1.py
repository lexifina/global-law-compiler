"""Other algorithms, same reviewer. Plain diagnostics only."""
import itertools as it,collections,sys,json,gzip,hashlib
from pathlib import Path as P
from reforder1 import evidence,scan,pair,diff
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
c=collections.Counter()
# Edge deletion via two-row recurrence; forced via spliced prefixes and suffixes.
def longest(x,y,banned=None):
 best=[0]*(len(y)+1)
 for a,u in enumerate(x):
  left=best;best=[0]
  for b,v in enumerate(y):
   best.append(1+left[b] if u==v and (a,b)!=banned else max(best[-1],left[b+1]))
 return best[-1]
def check(e,x,y,i,j):
 def force(k):return longest(x[:i],y[:k])+longest(x[i+1:],y[k+1:])+1
 opt=longest(x,y)
 assert e==dict(opt=opt,without=longest(x,y,(i,j)),via=force(j) if x[i]==y[j] else None,masked_via=force(j),
  alternatives=[k for k,t in enumerate(y) if t==x[i] and k!=j and force(k)==opt],skip=longest(x[:i]+x[i+1:],y)==opt)
words=[w for n in range(1,5) for w in it.product(range(2),repeat=n)]
for x,y in it.product(words,repeat=2):
 for i,j in it.product(range(len(x)),range(len(y))):
  check(evidence(x,y,i,j),x,y,i,j);c['binary_edges']+=1

def digest(b):return hashlib.sha256(b).hexdigest()
def values(d,src):
 raw=P('/data/lint',src['file']).read_bytes();assert d['sha']==src['sha']==digest(raw)
 # Character transitions, not byte patterns. Verify full token list and slice digests.
 text=raw.decode();runs=[];start=None
 for i,ch in enumerate(text+' '):
  if ch in '0123456789':
   if start is None:start=i
  elif start is not None:
   a=len(text[:start].encode());b=a+i-start
   runs.append(dict(char=start,start=a,end=b,value=int(text[start:i]),sha=digest(raw[a:b])));start=None
 assert runs==d['nums'];k=d['selected'];t=runs[k];end=t['end']
 for name in ('plant','stable'):
  if name=='plant':
   z=bytearray(raw);z[end-1]=48 if z[end-1]==57 else z[end-1]+1;move=0
  else:z=b'\n'+raw;move=1
  q=d[name];assert digest(z)==q['sha'];new=z[t['start']+move:end+move]
  assert (new==raw[t['start']:end])==bool(move)
  assert q['selected']==dict(start=t['start']+move,end=end+move,char=t['char']+move,sha=digest(new),value=int(new))
  c[name]+=1
 return [item['value'] for item in runs],k

for s,r,line in zip(json.load(gzip.open('sources.json.gz'))['rows'],json.load(gzip.open('refs.json.gz')),open('plain.jsonl'),strict=True):
 p=json.loads(line);assert s['id']==r['id']==p['id'];c['joins']+=1
 if 'blocked' in r:assert s['doc']['part']=='packet';continue
 x,i=values(r['english'],s['doc']);y,j=values(r['irish'],s['second'])
 assert (x[i]!=y[j])==p['hit'];check(r['lcs'],x,y,i,j)
 if r['role_cells']:
  # Actual fragments reconstructed in the observed local grammar. No external authority implied.
  for key,fields,lang in [('english',('first','second','article'),'en'),('irish',('article','first','second'),'ga')]:
   d=r[key];g,=d['groups'];raw=P('/data/lint',d['file']).read_bytes();piece=raw[g['start']:g['end']]
   assert digest(piece)==g['sha'];a,b,v=[d['nums'][g['positions'][k]]['value'] for k in fields]
   assert piece==(f'paragraphs {a} and {b} of Article {v}' if lang=='en' else f'Airteagal {a}({b}) agus ({v})').encode()
  assert r['selected_roles']==[['second'],['first']] and r['differences']==[] and r['lcs']['alternatives']==[j+1]
  assert r['lcs']['masked_via']<r['lcs']['opt'];c['crossed']+=1
 else:assert r['edge']=='required'
# Position-dependent controls including equal and repeated digits; one fault at a time.
for a,b,v in it.product((1,12,123),repeat=3):
 left=scan(f'paragraphs {a} and {b} of Article {v}'.encode(),'en')
 def sentence(t,u,w):return f'Airteagal {w}({t}) agus ({u})'.encode()
 base=sentence(a,b,v)
 for y in [base,b' 99 '+base,b'99 '+base+b' 99']:
  assert diff(pair(left,scan(y,'ga')))==[];c['stable_list']+=1
 for l,k in enumerate(('first','second','article')):
  z=[a,b,v];z[l]+=1
  assert diff(pair(left,scan(sentence(*z),'ga')))==[k];c['changed_list']+=1
 for y in [base+b'; '+base,base.replace(b'agus',b'')]:
  assert pair(left,scan(y,'ga')) is None;c['unpaired_list']+=1
print('IE verification',dict(c));assert c['crossed']==1
raw=(json.dumps(c,sort_keys=True)+'\n').encode()
if sys.argv[1]=='stage':
 with open('ref_tests.json','xb') as f:f.write(raw)
else:assert P('ref_tests.json').read_bytes()==raw
