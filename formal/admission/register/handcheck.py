import json,pyarrow.parquet as p,hashlib
from pathlib import Path as P
b=P('proofs/register');r=p.read_table(b/'audit.parquet',use_threads=False).to_pylist();assert (b/'prehand.sha').read_text()==hashlib.sha256(json.dumps([{k:d[k]for k in ('kind','id','family','statement','claim','reader','grade')}for d in r],sort_keys=True).encode()).hexdigest()
H=[json.loads(d['evidence'])['direction_review']for d in r if d['kind']=='Z3'and 'direction_review' in d['evidence']];assert len(H)==576 and len(set(h['family']for h in H))==48 and sum(bool(h['references'])for h in H)==356 and sum(h['observed']=='sat'for h in H)==345;print('claim, reader, grade and ID/statement digest matched; hand rows',len(H))
