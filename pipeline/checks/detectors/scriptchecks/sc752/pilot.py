from rule import *
from pathlib import Path
seed='sc752-in-D1-20261219-A'
r={x['key']:x for x in map(json.loads,open('proof'))};assert len(r)==136
sample=sorted(r,key=lambda k:H(seed+'|'+k))[:50]
def put(file,obj):Path(file).write_text(json.dumps(obj)+'\n')
put('pilot.json',dict(rule='sc752-inref D1 20261219.1',pool='India national nonfiscal operative references and express repeal',promoted_ids=sorted(r),seed=seed,count=len(r),random_sample_50=sample,proof_file=str(Path('proof').resolve()),read=0,real=0,verdict='pending'))
put('pairs.json',[r[k] for k in sample]);coords=[];rows=[]
for key in sample:
 h=r[key]['host'];rows.append(dict(key=key,cc='in',part='national',unit='in',level='acts',lang='en',act=h['act'],prov=h['prov'],kind='Dead references',words=h['words'],url=h['url'],evidence=h['wh'],why='Compare domestic citation with paired repeal and check applicability at snapshot',first=None,checked=[],found_by=['script'],status='flag',scope='law',observations=1.0,ambiguous=False,detector='sc752-inref',version='20261219.1',also=[]))
 coords.append(dict(version='v3-draft-2026-12-18T16:20Z',key=key,provision_sha256=h['ph'],utf8_start=h['index_start'],utf8_end_exclusive=h['index_start']+len(h['words'].encode()),occurrences=1,quote_sha256=h['wh']))
put('coordinates-v2.json',coords);put('nd-sc752-inref-01.json',rows)
