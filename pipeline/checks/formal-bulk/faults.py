"""Disposition file. A mismatch is a discrepancy to investigate, not an adjudication of parser fault."""
from pathlib import Path
import json,gzip,hashlib,time
from collections import Counter
from summarize import save,D
by=Counter();seen=set();receipts={};clock=time.process_time()
with open('tree_faults.jsonl.new','w') as f:
 def emit(key,d):
  if key in seen:return
  seen.add(key);by[d['kind']]+=1;f.write(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n')
 for layer,r in [('v2',Path('.')),('v3',Path('broad')),('v4',Path('extra')),('v5',Path('literal')),('v6',Path('locus')),('v7',Path('transit'))]:
  if not (r/'qa/overlay.json').exists():continue
  m=D(r/'qa/current.json');receipts[layer]=dict(qa=m['sha256'],batches=len(m['batches']))
  for b in m['batches']:
   with gzip.open(r/'index'/(b+'.faults.gz')) as g:
    for line in g:
     p,u,fp,z,*fields=json.loads(line);emit((p,u,fp,z),dict(layer=layer,b=b,part=p,unit=u,fp=fp,kind=z,fields=fields))
  overlay=D(r/'qa/overlay.json');extra=overlay['extra'] if overlay['receipt']==m['sha256'] else {}
  with gzip.open(r/'qa/current.gz') as g:
   for line in g:
    if b'disagree' not in line:continue
    h=json.loads(line);p=h['part'];u=h['unit']
    if h['file_ok'] or h['id'] in extra:continue
    for fp,(s,val) in h['sources'].items():
     if s=='disagree':emit((p,u,fp,s),dict(layer=layer,b=h['b'],part=p,unit=u,fp=fp,kind='file-disagree',evidence=val))
  assert D(r/'qa/current.json')['sha256']==m['sha256']
f=Path('tree_faults.jsonl');f.with_suffix('.jsonl.new').replace(f);out=dict(path=f.name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),by_kind=by,checked=receipts,cpu=round(time.process_time()-clock,3),note='Distinct suspect records by unit, fp, symptom; raw label vs normalized path and available-file disagreements in QA. May reflect markup/edition; no imputation of cause. No file or stale signatures separately quarantined.')
save('faults.json',out);print(by)
