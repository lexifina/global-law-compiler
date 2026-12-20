"""Original review, not gate-owner assessment."""
import collections as C,json,gzip,hashlib,sys
from pathlib import Path as P
assert __debug__ and sys.argv[1:] in (['stage'],['check'])
stage=sys.argv[1]=='stage';H=lambda b:hashlib.sha256(b).hexdigest();who=P('reviewer').read_text().strip()
lookup=lambda name:map(json.loads,P(name).read_bytes().splitlines())
rows=json.load(gzip.open('sources.json.gz'))['rows'];codes=json.load(open('codes.json'))
meta=json.load(open('batch.json'));index=C.defaultdict(list);labels=C.Counter();refs=set()
def shape(r):
 l,h=r['domain'];return (h-l,tuple(sorted((a-l,b-l) for a,b in r['rules']['rows'])))
for s in rows:index[shape(s)].append(s['id'])
results=[];n=0;defects=C.Counter();sz=C.Counter()
for i,r,m,p,q,t in zip(meta['ids'],rows,lookup('manifest.stage' if stage else 'manifest.jsonl'),lookup('plain.jsonl'),lookup('official.jsonl'),lookup('point.jsonl'),strict=True):
 assert i==r['id']==m['original_id']==p['id']==q['id']==t['id'] and r['quality']==q
 assert q['verified']==['L012'] and q['strength']=='plain' and q['remaining']==['L014','L017']
 assert set(q['failed'])==set('L001 L002 L005 L006 L015 L016 L017 audit fault search strength unique witness'.split())
 assert q['original']==q['remaining']+(['L018'] if r['provenance']['src']=='unlocated' else [])
 assert q['evidence']==m['source'] and m['reviewer']==who
 assert not (m['excellent_after'] or m['excellent_before'] or q['excellent'] or any(q['points'].values()))
 assert m['change'] and m['why'] and q['review_sha'] is None
 for d in (r['doc'],r['second']):
  if d:labels[d['cc']]+=1;refs.add((d['cc'],d['act_id']))
 z=shape(r);other=next((x for x in index[z] if x!=i),None);n+=bool(other)
 o=r['lift'];assert o['query_only']=='sat' and o['plus']=='unsat'
 assert set(o['drop'])==set(o['facts']) and set(p['empty_core'])=={k for k,v in o['drop'].items() if v=='sat'}
 assert set(o['core'])-set(p['held_surplus'])==set(p['empty_core'])
 assert p['clean_witness']==p['swap_witness'] and p['twin']==[p['clean_witness']]*2
 assert q['query']==['unsat'] and r['provenance']['global_twin']==False
 reason=[
  'No inference beyond encoded counts; legal scope unverified.',
  'Opposite outcome exists; fixed unequal marks force this profile.',
  'One reading supplies both; second execution is not clearance.',
  'Arithmetic replay not using solver labels; no independent law target.',
  'Background witness '+str(p['background'])+'; empty only after rows.',
  'No sign argument needed; different singleton inputs determine result.',
  'Upper-only mutant survives all originals plus twins. See point-counts.',
  'Literal inputs supplied.',other or 'No further row-order peer in group; shared meet subsumes.',
  'No audited proof consumer shown.', 'Historical swap flips at '+str(p['swap_witness']),
  'Official verified L012.', 'Conflict pair: '+', '.join(p['empty_core']),
  'Official remaining: same reading.', 'No independent admission of marks, box, units or joins.',
  'Nonessential endpoints: '+', '.join(sorted(set(o['drop'])-set(p['empty_core'])))+'; held surplus '+str(p['held_surplus']),
  'Official remaining: fixed comparison.',r['provenance']['src']+' / '+r['provenance']['second']+' historical only; not a binding clearance.',
  'Total erasure admits both signs.'
 ]
 notes=dict(zip(sorted(codes),reason,strict=True));defects.update(q['original']);sz[len(p['held_surplus'])]+=1
 angles={'faithfulness':'block','reuse':'block','generality':'block','robustness':'changes needed','scope':'block'}
 results.append(dict(id=i,reviewer=who,profile='REVIEW.md',original=q['original'],notes=notes,angles=angles,
  closest_after_row_sort=other,program=p['program_key'],remaining=q['remaining'],point=t['explanation'],plain=p['replay']))
print('normalized',len(index),'with peer',n,'labels',len(labels),'refs',sum(labels.values()),'keys',len(refs),'historical',defects,'held surplus',sz)
b=gzip.compress(''.join(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n' for r in results).encode(),mtime=0)
if stage:
 with open('reviews.jsonl.gz','xb') as f:f.write(b)
else:assert P('reviews.jsonl.gz').read_bytes()==b
