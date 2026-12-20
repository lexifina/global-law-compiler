'''Check scoped W05 overlay against pinned inventory and held bytes. No import from authors.''' 
import json,gzip,hashlib,unicodedata as U,collections
from pathlib import Path as P
import pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
if not __debug__:raise RuntimeError()
r=P('proofs/register');q=P('proofs/repair');base=P('/data/lint');H=lambda b:hashlib.sha256(b).hexdigest()
M={r/'audit.parquet':'366c25f91bb490fd7a4708a920ddcd52c443080a935e29ba0527bfa805e1b541',q/'overlay2.json':'598a8192109140a3593deb1bdb3810e9893b5760074e32da93b13b94e5afc1ff',q/'v2.sha':'cb4858c9c4b92507ec3eaf6e5c8de8fe867c2b2a6cc87e9d8dedb754fa5ceb0b',q/'digits.gz':'02a6262ec22fcc1a4b3d3235838a88ce469c12467477cbc3f8b198ab5ea000e7'}
for p,h in M.items():assert H(p.read_bytes())==h
A={x['id']:x for x in pq.read_table(r/'audit.parquet',columns=['id','codes','statement','evidence'],use_threads=False).to_pylist()if x['codes']=='L014 L017'}
C=collections.Counter();seen=set();files=set()
for n,(a,b)in enumerate(zip(json.loads((q/'overlay2.json').read_text()),map(json.loads,gzip.open(q/'digits.gz')),strict=True),1):
 i=a['id'];assert i==b['id'] and i not in seen and a['clear']==['L014'] and not (a['used']or a['search'])and a['reason'].startswith(f'Digits row {n}:');seen.add(i);x=A[i];Q=json.loads(x['evidence'])['record']['question'];values=[]
 for s,d in zip(b['sides'],[Q['doc'],Q['second']],strict=True):
  assert s['file']==d['file'] and '..'not in s['file'] and s['file'].startswith('corpora/');p=base/s['file'];buf=p.read_bytes();files.add(str(p));assert H(buf)==s['sha']==d['sha']and d['start']==0 and d['end']==len(buf)
  text=buf.decode();ix=-1;decimal=False
  for pos,c in enumerate(text):
   if U.category(c)=='Nd':
    if not decimal:ix+=1
    if ix==s['index']:break
    decimal=True
   else:decimal=False
  assert ix==s['index']and s['char']==pos;v=0;j=pos
  while j<len(text)and U.category(text[j])=='Nd':v=v*10+U.decimal(text[j]);j+=1
  assert v==s['original']==s['second']and s['printed']==text[pos:j];a0,z0=s['start'],s['end'];assert buf[:a0].decode()==text[:pos]and buf[z0:].decode()==text[j:]and H(buf[a0:z0])==s['span'];values.append(v);C['verified slots']+=1
 l,t=values;assert b['different']==(l!=t) and json.loads(x['statement'])==[b['domain'],dict(mode='either',a=[[l,l]],b=[[t,t]])];C['not equal'if l!=t else 'equal']+=1
C['files']=len(files);C['cases']=len(seen);print(C);assert len(seen)==3181
(r/'digitspointer.json').write_text(json.dumps(dict(accepted='Scope: literal digit group at each supplied position, conditional only. L014 not cleared for pair choice, labels, roles or legal identity; L017 open. No solver use or admission.',counts=C,files={str(k):v for k,v in M.items()}),indent=1))
