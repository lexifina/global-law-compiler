"""KE lexical stress, not an independent legal reading.
Absolute byte offsets are half-open. Never infer the destination's content.
"""
import sys,json,re,hashlib,gzip,collections as C
from pathlib import Path
import pyarrow as pa,pyarrow.parquet as pq
sys.path.insert(0,'../tools')
from address_panel1 import parse
assert __debug__
pa.set_cpu_count(1);pa.set_io_thread_count(1)
H=lambda b:hashlib.sha256(b).hexdigest()
R={x['id']:x for x in json.load(gzip.open('sources.json.gz'))['rows']}
ids=json.load(open('batch.json'))['ids']
rows=pq.read_table('../../../register/audit.parquet',columns=['id','evidence'],filters=[('id','in',ids)],use_threads=False).to_pylist()
Q={x['id']:json.loads(x['evidence'])['record']['question'] for x in rows}
assert len(rows)==len(ids)==len(Q)==len(R)==57 and set(R)==set(ids)==set(Q)
root=Path('/data/lint');held={};counts=C.Counter()

def locate(d):
 p=(root/d['file']).resolve(strict=True)
 assert d['part']=='national' and p.is_relative_to(root/'corpora/kenya-law') and p.suffix=='.md'
 a,b=d['start'],d['end'];assert 0<=a<b<=p.stat().st_size
 if p not in held:held[p]=p.read_bytes()
 raw=held[p];assert H(raw)==d['sha'];data=raw[a:b];assert len(data)==b-a
 return data,dict(file=d['file'],span=[a,b],sha=d['sha'],slice_sha=H(data),label=d['prov_id'])

def ticks(q,data,base):
 m=re.match(r'Literal joint endpoints at characters (\d+):(\d+); require x at least (\d+) and at most (\d+),',q['scope']);assert m
 a,b,x,y=map(int,m.groups());text=data.decode('utf-8');token=text[a:b].encode()
 assert token==f'{x} to {y}'.encode() and q['rules']=={'rows':[[x,q['domain'][1]],[0,y]]}
 target=base+len(text[:a].encode());stops=[]
 for h in re.finditer(rb'(?<!\w)'+re.escape(token)+rb'(?!\w)',data):
  begin=data.rfind(b'\n',0,h.start())+1; end=data.find(b'\n',h.end());end=len(data) if end==-1 else end
  stops.append(dict(span=[base+h.start(),base+h.end()],line=[base+begin,base+end],line_sha=H(data[begin:end])))
 selected,=[p for p in stops if p['span'][0]==target]
 assert len({s['line_sha'] for s in stops})==len(stops)>1
 counts['tick_swaps']+=len(stops)-1
 return dict(token_sha=H(token),selected=selected,candidates=stops,role='range',
             bounds=[[target,target+len(str(x))],[target+len(token)-len(str(y)),target+len(token)]])

def table(q,data,base):
 order,n,f,k=parse(q);key=k.encode();rx=rb'(?<!\w)'+key+rb'(?!\w)'
 hits=[]
 for h in re.finditer(rx,data):
  left,right=data[:h.start()],data[h.end():];tag='other'
  if re.search(rb'(?:^|\n)\(?$',left) and right.startswith((b'. ',b') ')):tag='heading'
  if re.search(rb'\b(?:paragraphs?|section) $',left,re.I):tag='reference'
  if re.search(rb'\bsubsection \($',left,re.I):
   t=re.match(rb'\)\s*\(([a-z])\)',right);tag='item:'+t[1].decode() if t else 'bare'
  hits.append(dict(span=[base+h.start(),base+h.end()],tag=tag))
 # A role is not printed by this locator. It only recognizes a reference slot.
 wanted=f if f.startswith('item:') else 'reference'
 candidates=[h for h in hits if h['tag']==wanted];assert candidates
 counts['extra_digit_hits']+=len(hits)-1;counts['ambiguous_after_tag']+=len(candidates)>1
 counts['wrong_item_swaps']+=sum(h['tag'].startswith('item:') and h['tag']!=wanted for h in hits)
 counts['first_not_candidate']+=hits[0] not in candidates
 return dict(token_sha=H(key),role=f,hits=hits,candidates=candidates)

for i in ids:
 r=R[i];q=Q[i];d=q['doc'];assert not q['second'] and all(d[k]==v for k,v in r['doc'].items())
 if r['provenance']['src']=='match':
  data,loc=locate(d);fn=table if q['unit']=='table row' else ticks;counts[fn.__name__]+=1
  result=dict(source=loc,lexical=fn(q,data,d['start']),status='locator only')
 else:
  assert r['provenance']['src']=='unlocated';counts['packet_only']+=1;result=dict(status='packet only')
 print(json.dumps(dict(id=i,**result),separators=(',',':'),sort_keys=True))
print('locator',len(held),'files',dict(counts),file=sys.stderr)
