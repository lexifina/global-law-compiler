"""Attach optional arithmetic evidence only for exactly the frozen, paired inputs."""
from pathlib import Path
import json,hashlib
root=Path(__file__).resolve().parent
read=lambda p:json.loads((root/p).read_bytes())
H=lambda p:hashlib.sha256((root/p).read_bytes()).hexdigest()
def memo(core):
 if not (root/'consumer/seal.json').is_file():return core
 seal=read('consumer/seal.json');r=read('consumer/check.json')
 assert seal['receipt']==H('consumer/check.json') and r['inputs']==H('consumer/inputs.json') and r['consumer']==H('consumer/run.py') and r['fold']==H('consumer/pairs.py')
 by={t['type']:t for t in core['types']};m=r['memo'];assert r['pins']['build']==H('consumer/build.sha') and r['pins']['exe']==H('consumer/steps') and m['memo_sha']==H('consumer/memo-'+r['pins']['build']+'.txt')
 for k,x in r['totals'].items():
  d={'fbchain':'broad','fbsuffix':'extra'}[k]
  if any(H(p)!=v for p,v in seal[d].items()):
   core['pair_program']='Snapshot changed. Rerun changed folds then consumer/run.py. No arithmetic evidence attached.';return core
 for k,x in r['totals'].items():
  t=by[k];assert (t['provisions'],t['questions'],t['flags'])==(x['provisions'],x['questions'],x['emitted_hits'])
  t['method'].append('native Juris.jumps + dupTest on pairs only');t['pair_program']=x
 core['pair_program']=dict(receipt=seal['receipt'],pins=r['pins'],all_keys=m['required'],all_pairs=r['raw_pairs'],keys_with_emissions=r['selected_keys'],emitted=r['all_questions'],disagreements=r['disagreements'],memo=m,fold_worker_cpu_s=r['fold_cpu'],wll_python_cpu_s=r['process_cpu'],new_proofs=0,scope='Reuses two previously audited mathematical functions on ordered pairs of ordinal Ints. Every L group; ALL emitted anomalies keyed to stored pairs, clean step multiplicities reconstructed from L and reconciled per unit/language. Suppressed incl restarts not flags. V3/V4 overlap. Not verification of extraction, filtering, style, sibling relation, Python fanout or law; new consumer not independently admitted. Counts are uses, no proof credit.')
 return core
