# Same population test as oldcredit on moving ledger. No individual rows exported.
import json,hashlib,collections
from pathlib import Path as P
import pyarrow.parquet as pq
R=P('proofs/register'); C=collections.Counter
p=P('detect/ledger/findings.parquet');h=lambda f:hashlib.sha256(f.read_bytes()).hexdigest(); digest=h(p)
rows=pq.read_table(p,columns=['scope','status','origin','found','nominated','wave'],use_threads=False).to_pylist();assert digest==h(p)
base=json.load((R/'credit.json').open());assert len(base['credit'])==26
z={'sha256':digest,'summary':{}}
for k in ['official','copy']:
 r=[a for a in rows if a['scope']=='law' and a['status']==k];assert r
 def counts(f):return {b:sum(b in a[f] for a in r)for b in ('Z3','Lean')}
 z['summary'][k]={'records':len(r),'shortlisted':counts('nominated'),'credited':counts('found')}
 if k=='official':
  q=[a for a in r if a['wave']==5]; a={x['origin']:x for x in q};w=base['credit'][-1]['checks']
  print('W05 overlap',len(a),len(w),sum(t['id']in a for t in w))
  z['w05_unchanged']=len(a)==len(w)==len(q)==10 and all(t['id']in a and ('Z3'in a[t['id']]['nominated'])==t['alarm'] and sorted(a[t['id']]['found'])==sorted(t['other'])for t in w)
print(z); f=R/'ledger52.json';assert not f.exists();f.write_text(json.dumps(z,indent=1))
