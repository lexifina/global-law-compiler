"""Probe fixed readings vs re-scan and role join.
Only byte placement and mechanical token tests. No gate, no legal equivalence.
"""
import gzip,sys,json,re,hashlib,collections as C
from pathlib import Path as P
from roles_limits1 import scan,encode
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
sha=lambda b:hashlib.sha256(b).hexdigest()
c=C.Counter();results=[]

def check(doc,d,at):
 assert doc['file']==d['file'];raw=(P('/data/lint')/d['file']).read_bytes();assert sha(raw)==doc['full_sha']==d['sha']
 target=None;seen=C.Counter()
 for m,t in zip(re.finditer(rb'[0-9]+',raw),doc['tokens'],strict=True):
  assert list(m.span())==t['span'] and sha(m[0])==t['sha'] and m[0]==str(t['number']).encode()
  u,v=t['cue'];assert 0<=u<=m.start() and m.end()==v and sha(raw[u:v])==t['cue_sha']
  seen[t['role']]+=1;assert t['rank']==seen[t['role']]
  assert len(raw[:m.start()].decode())==t['char']
  if t['char']==at:target=t
 assert target is not None
 return raw,target

def test(r,entry):
 i=r['id'];assert i==entry['id'];a,b,m,n=map(int,re.findall(r'[0-9]+',r['scope']))
 (en,x),(fil,y)=[check(doc,r[d],off) for doc,d,off in zip(entry['files'],('doc','second'),(a,b),strict=True)]
 assert [x['number'],y['number']]==[m,n] and entry['selected']['spans']==[x['span'],y['span']]
 assert (m!=n)==entry['selected']['different'];cat=entry['area']
 # Cross-check reference role by immediate printed markers at the selected locations, without normalization.
 crossed=False
 if cat=='possible reference':
  crossed=en[:x['span'][0]].endswith(b'paragraph (')
  assert crossed or en[:x['span'][0]].endswith(b'Section ')
  assert fil[:y['span'][0]].endswith((b'Seksyon ',b'Sekyon '))
  if crossed:
   assert b'Section '+str(n).encode()+b' hereof' in en and b'Talatataan '+str(m).encode()+b' nito' in fil
 assert crossed==(x['role']!=y['role']);c['crossed']+=crossed
 # Independent span for the FIL test site. Compare same role, not the known mispair.
 if crossed:
  pos=fil.index(b'Talatataan ')+len(b'Talatataan ');end=pos+len(str(m));original=m
 else:pos,end=y['span'];original=n
 assert entry['matched_by_role'][0]['spans'][1]==[pos,end]
 def classify(raw):
  pick,=[t for t in scan(raw) if (t['role'],t['rank'])==(x['role'],x['rank'])]
  return pick['number']!=m,pick['span']
 def probe(tag,raw,predicted,where):
  result,span=classify(raw);assert result==predicted and span==where
  c[tag]+=1
  return [tag,sha(raw),predicted,result,span]
 # Text twins force both signs, not by inference from the original. The number is never used to select a role.
 trials=[probe('unchanged',fil,m!=original,[pos,end])]
 for tag,num,sign in [('clean',m,False),('fault',m+1,True)]:
  sub=str(num).encode();raw=fil[:pos]+sub+fil[end:]
  trials.append(probe(tag,raw,sign,[pos,pos+len(sub)]));c[tag+'_changes']+=raw!=fil
 # Insert multibyte punctuation before the body leader? leader must stay anchored, so insert before a nonleader cue.
 if cat!='heading':
  cue=next(t['cue'][0] for t in entry['files'][1]['tokens'] if t['span']==[pos,end])
  if x['role']!='initial-item':
   pad='— '.encode();raw=fil[:cue]+pad+fil[cue:];trials.append(probe('byte_shift',raw,m!=original,[pos+len(pad),end+len(pad)]))
 # Enumerate every same-digit substitution at a different byte span. It preserves *all* value-based observations.
 found=[]
 for j,(raw,t) in enumerate(((en,x),(fil,y))):
  digs=raw[slice(*t['span'])]
  for ma in re.finditer(rb'(?<![0-9])'+digs+rb'(?![0-9])',raw):
   if list(ma.span())==t['span']:continue
   assert sha(ma[0])==t['sha'];found.append([j,list(ma.span())])
 assert found==[z[:2] for z in entry['same_digits_other_position']]
 c['relocations']+=len(found);c['relocatable']+=bool(found)
 results.append(dict(id=i,trials=trials))

for r,e in zip(json.load(gzip.open('sources.json.gz'))['rows'],map(json.loads,gzip.open('roles.jsonl.gz')),strict=True):test(r,e)
content=gzip.compress(b''.join(map(encode,results)),mtime=0);dest=P('role-tests.jsonl.gz')
if sys.argv[1]=='stage':
 with dest.open('xb') as stream:stream.write(content)
else:assert dest.read_bytes()==content
print('Role checks',dict(c))
