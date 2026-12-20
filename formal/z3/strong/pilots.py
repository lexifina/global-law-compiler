"""Exact provision bridge; raw outer separator whitespace retained as byte offsets."""
from run1 import *
from copy import deepcopy
root=Path.home()/'passrun'
def trim(r):
 text=r['text'];k=len(text)-len(text.lstrip());end=len(text.rstrip());t=text[k:end];src=r['source']
 if not t:return
 if k or end<len(text):
  src['raw_span']=[src['start_byte'],src['end_byte']];src['end_byte']=src['start_byte']+len(text[:end].encode());src['start_byte']+=len(text[:k].encode());src['sha256']=digest(t);r['text']=t
  for f in r['fields']:
   f['start']-=k;f['end']-=k
   if f['start']<0 or f['end']>len(t):return
 return r

def resolver(x,d,c):
 cc=x['cc'];path=x['path'];keys={}
 def fault(s,e):c['tree_rejected']+=1
 def insert(r):
  if not trim(r) or len(r['text'])>150000 or not eligible(r['text']):return
  s=r['source'];k=(s['act'],s['sha256']);keys[k]=r if k not in keys else None
 def lookup(src,text):
  r=keys.get((src['act'],digest(text)))
  if r and r['text']==text:
   r=deepcopy(r);r['source'].update(src);return r
 def approve(n):
  ext=n.get('ext') or {};file=ext.get('file') or '';a=ext.get('act')
  if cc=='jp':
   m=re.match(r'^(act/\d{4}/[^/]+)/',file)
   if not m:return
   a=m[1]
  if a in d:return dict(act=a,file=file,compiler=pin,collection=path,commit=x['commit'])
 if path=='index/jp' or path=='index/ee':
  jp=cc=='jp';pin='c995b72d' if jp else '21788ace';dirs=sorted((root/'glc-p5-jp/gen3').glob('s[0-9]*')) if jp else [root/'glc-p2-ee/gen3']
  for dr in dirs:
   ready();m=json.loads((dr/'manifest.json').read_text())
   require((m.get('commit','').startswith(pin) and m['input']['corpus_pin']==x['commit']) if jp else (m['run'].endswith(pin[:7]) and m['pin']==x['commit']),'pin mismatch')
   if not any((dr/"tables").glob("node.jsonl*")):c["empty_shard"]+=1;continue
   for r in trees1.shard(dr,approve,fault):insert(r)
   c['shards']+=1
 elif (Path('bridge')/cc).exists():
  with gzip.open(Path('bridge')/cc,'rt') as f:
   for line in f:
    r=json.loads(line)
    if r['source']['act'] in d:insert(r)
 else:c['no_direct_adapter']=1
 c['prelinked']=len(keys)
 return lookup
