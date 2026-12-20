"""LU via IT held locator diagnostics only.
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
assert len(rows)==len(ids)==len(Q)==50
root=Path('/data/lint');meta=root/'intl/corpora/eu-legislation/metadata.jsonl'
held={}; counts=C.Counter()

def locate(d):
 p=(root/d['file']).resolve(strict=True)
 if d['part']=='national':assert p.is_relative_to(root/'corpora/luxembourg-law') and p.suffix=='.md'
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
 assert item['official_in_force_flag'] is True and item['raw_register_dates']['eov']==[end]
 assert origin=='Cellar register snapshot 2026-12-11 (raw/cellar)'
 def span(text):
  b=text.encode();assert raw.count(b)==1
  j=d['start']+raw.index(b);return [j,j+len(b)]
 fields={k:span('"'+k+'":'+json.dumps(v,separators=(',',':'))) for k,v in
         [('celex',key),('ended',end),('eov',[end]),('official_in_force_flag',True),('date_source',origin)]}
 want=dt.date.fromisoformat(re.fullmatch(r'Held snapshot (\d{4}-\d\d-\d\d), no legal effect inferred',q['edition'])[1])
 assert q['scope'].startswith('Assume request on 16 December 2026;') and want==dt.date(2026,12,16)
 day=dt.date.fromisoformat(end).toordinal();n=want.toordinal()
 assert q['rules']=={'rows':[[n,n],[0,day]]} and day<n
 return dict(**tag,fields=fields,key=key,end=end,ordinal=day,scenario_ordinal=n,source=origin)

import gzip
from horizon1 import ordinal
from impossible1 import meet
R={r['id']:r for r in json.load(gzip.open('sources.json.gz'))['rows']}
quality=pq.read_table('../../../quality.parquet',filters=[('id','in',ids)],use_threads=False).to_pylist()
assert len(quality)==len(ids) and {x['id']:x for x in quality}=={k:v['quality'] for k,v in R.items()}
# Is it enough to check the string, date, or arithmetic? Rebind to each other
# ISO date occurrence in this one metadata slice. Keep the synthetic request
# and the equality twin fixed. Widen just the outer box if the alternative
# would not fit it. Compare actual day membership, including the day after end.
def dates(q,ref):
 raw,tag=locate(q['second']);base=tag['span'][0];j=raw.index(b'"ended":"')+9
 chosen=ref['fields']['ended'];assert chosen==[base+j-9,base+j+11]
 day,n=ref['ordinal'],ref['scenario_ordinal'];assert ordinal(dt.date.fromisoformat(ref['end']))==day
 slab=raw.decode();u=re.findall(r'(?<![0-9])[0-9]{4}-[0-9]{2}-[0-9]{2}(?![0-9])',slab)
 out=[]
 for m,tok in zip(re.finditer(rb'(?<![0-9])[0-9]{4}-[0-9]{2}-[0-9]{2}(?![0-9])',raw),u,strict=True):
  assert m[0]==tok.encode();v=ordinal(dt.date.fromisoformat(tok));h=max(n,v)+1
  def status(d,x):return bool(meet(0,h,x,x,0,d))
  same=status(v,n)==status(day,n)
  assert same==(v<n) and status(n,n)
  sep=[x for x in [day,day+1] if status(day,x)!=status(v,x)]
  assert bool(sep)==(v!=day) and len(sep)<=1
  out.append(dict(span=[base+m.start(),base+m.end()],token=tok,ordinal=v,chosen=m.start()==j,
                  same_signs=same,outer_changed=h!=q['domain'][1],extra_witness=sep))
 assert sum(r['chosen'] for r in out)==1 and next(r for r in out if r['chosen'])['ordinal']==day
 # An engine trusting both duplicated values still accepts a coordinated rewrite.
 old=ref['end'].encode();fake=dt.date.fromordinal(day-1).isoformat().encode();assert raw.count(old)==2 and fake not in raw
 def agrees(b):
  item=json.loads(b);return [item['dates']['ended']]==item['raw_register_dates']['eov']
 assert agrees(raw) and not agrees(raw.replace(old,fake,1))
 alt=raw.replace(old,fake);assert agrees(alt) and hashlib.sha256(alt).hexdigest()!=tag['slice_sha']
 # A shared screen from W02 would discard this record. No inference about its effect.
 assert json.loads(raw)['official_in_force_flag'] is True
 return out

by_key={}
for i,q in sorted(Q.items()):
 d=q['doc'];assert q['rules']==R[i]['rules'] and q['domain']==R[i]['domain']
 if d['part']=='packet':assert q['unit']=='civil day ordinal';counts['skip_packet']+=1;continue
 data,tag=locate(d);off=d['start'];out=dict(id=i,doc=tag)
 if q['second']:
  ref=end_row(q);spans=[]
  for m in re.finditer(rb'(?i)\bdirective\s+([0-9]{4})/([0-9]+)/UE\b',data):
   if '3'+m[1].decode()+'L'+m[2].decode().zfill(4)==ref['key']:
    spans.append([off+m.start(),off+m.end()])
  assert spans; k=ref['slice_sha']
  if k not in by_key:by_key[k]=dates(q,ref)
  assert ref['scenario_ordinal']==q['twin']['rules']['rows'][1][1]
  out.update(second=ref,reference=spans,iso=by_key[k],flag=True);counts['register']+=1
 else:
  order,n,feature,key=parse(q);assert key=='30' and feature=='role:person'
  def candidates(body):
   return [[off+m.start(),off+m.end()] for m in re.finditer(rb'\barticle\s+'+key.encode()+rb'\b(?![-.]\w)',body)]
  spans=candidates(data);assert len(spans)==1 and candidates(b'article 30.') and not candidates(b'article 300 et article 30-bis')
  out.update(reference=spans,feature=feature,requested=key);counts['table_literal']+=1
 print(json.dumps(out,sort_keys=True,separators=(',',':')))
assert len(by_key)==1 and counts==dict(skip_packet=45,register=4,table_literal=1)
print('locator',dict(counts),'files',len(held),'wrong (same signs, same day)',dict(C.Counter((v['same_signs'],not v['extra_witness']) for a in by_key.values() for v in a if not v['chosen'])),file=sys.stderr)
