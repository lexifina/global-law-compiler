"""held locator diagnostics only.
Half-open byte spans, not article/temporal applicability determinations.
"""
import sys,json,re,hashlib,collections as C,datetime as dt
import pyarrow as pa,pyarrow.parquet as pq
from pathlib import Path
sys.path.insert(0,'../tools')
from address_panel1 import parse
assert __debug__
pa.set_cpu_count(1);pa.set_io_thread_count(1)
ids=json.load(open('batch.json'))['ids']
rows=pq.read_table('../../../register/audit.parquet',columns=['id','evidence'],filters=[('id','in',ids)],use_threads=False).to_pylist()
Q={x['id']:json.loads(x['evidence'])['record']['question'] for x in rows}
assert len(rows)==len(ids)==len(Q)==57
root=Path('/data/lint');meta=root/'intl/corpora/eu-legislation/metadata.jsonl'
held={}; counts=C.Counter()

def locate(d):
 p=(root/d['file']).resolve(strict=True)
 if d['part']=='national':assert p.is_relative_to(root/'corpora/italy-law') and p.suffix=='.md'
 else:assert d['part']=='intl' and p==meta
 a,b=d['start'],d['end'];assert 0<=a<b<=p.stat().st_size
 with p.open('rb') as f:
  if p not in held:
   h=hashlib.sha256()
   for block in iter(lambda:f.read(1<<20),b''):h.update(block)
   held[p]=h.hexdigest()
  assert held[p]==d['sha']; f.seek(a);data=f.read(b-a)
 assert len(data)==b-a
 return data,dict(file=d['file'],span=[a,b],sha=d['sha'],slice_sha=hashlib.sha256(data).hexdigest(),label=d['prov_id'])

def end_row(q):
 d=q['second'];raw,tag=locate(d);item=json.loads(raw)
 assert json.dumps(item,ensure_ascii=False,separators=(',',':')).encode()==raw
 key=item['celex'];end=item['dates']['ended'];origin=item['date_source']
 assert key==q['law']==d['act_id'] and d['prov_id']==key+'#register'
 assert item['official_in_force_flag'] is False and item['raw_register_dates']['eov']==[end]
 assert origin=='Cellar register snapshot 2026-12-11 (raw/cellar)'
 def span(text):
  b=text.encode();assert raw.count(b)==1
  j=d['start']+raw.index(b);return [j,j+len(b)]
 fields={k:span('"'+k+'":'+json.dumps(v,separators=(',',':'))) for k,v in
         [('celex',key),('ended',end),('eov',[end]),('official_in_force_flag',False),('date_source',origin)]}
 want=dt.date.fromisoformat(re.fullmatch(r'Held snapshot (\d{4}-\d\d-\d\d), no legal effect inferred',q['edition'])[1])
 assert q['scope'].startswith('Assume request on 16 December 2026;') and want==dt.date(2026,12,16)
 day=dt.date.fromisoformat(end).toordinal();n=want.toordinal()
 assert q['rules']=={'rows':[[n,n],[0,day]]} and day<n
 return dict(**tag,fields=fields,key=key,end=end,ordinal=day,scenario_ordinal=n,source=origin)

def articles(data,offset,key):
 # Lexical control: a word boundary alone cannot exclude a suffixed number.
 b=key.encode();plain=[];suffix=[];commas=[]
 for m in re.finditer(rb'(?i)\barticolo\s+'+b+rb'\b(-[a-z]+)?',data):
  (suffix if m[1] else plain).append([offset+m.start(),offset+m.end()])
 for m in re.finditer(rb'(?i)\bcomma\s+'+b+rb'\b(?!-[a-z])',data):
  commas.append([offset+m.start(),offset+m.end()])
 return dict(key=key,bare=plain,suffixed=suffix,comma=commas)

for i,q in sorted(Q.items()):
 d=q['doc']
 if d['part']=='packet':counts['skip_packet']+=1;continue
 assert d['part']=='national'
 data,tag=locate(d);off=d['start'];out=dict(id=i,doc=tag)
 if q['second']:
  ref=end_row(q);spans=[]
  for m in re.finditer(rb'(?i)\bdirettiva\s+([0-9]{4})/([0-9]+)/CE\b',data):
   if '3'+m[1].decode()+'L'+m[2].decode().zfill(4)==ref['key']:
    spans.append([off+m.start(),off+m.end()])
  assert spans;out.update(second=ref,reference=spans);counts['register']+=1
 else:
  _,_,feature,key=parse(q);ctrl=articles(data,off,key)
  assert articles(('Articolo '+key+'.').encode(),0,key)['bare']
  mut=articles(('Articolo '+key+'-novies.').encode(),0,key)
  assert not mut['bare'] and mut['suffixed']
  out.update(lexical=ctrl,feature=feature)
  counts['bare' if ctrl['bare'] else 'suffix_only' if ctrl['suffixed'] else 'no_literal']+=1
 print(json.dumps(out,sort_keys=True,separators=(',',':')))
print('held locator probes',dict(counts),'files',len(held),file=sys.stderr)
assert counts==dict(skip_packet=39,register=6,bare=10,suffix_only=1,no_literal=1)
