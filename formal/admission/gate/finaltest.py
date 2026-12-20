from main import *
import gzip
mode=sys.argv[1]
if mode=='finalchallenge':stream=map(json.loads,(HERE/'finalchallenge.jsonl').open())
else:
 def cards():
  for f in sorted((HERE/'cards').glob('*.json')):
   q=json.loads(f.read_bytes());lean=q['kind']=='Lean'
   if mode=='lean' and not lean or mode=='smt' and lean:continue
   yield dict(card=q,program=f.with_suffix('.lean'if lean else '.smt2').read_text())
 stream=cards()
with gzip.open(HERE/(mode+'.audit.gz'),'wt')as f:
 for idx,x in enumerate(stream,1):
  r=run(x);print(J(r),file=f);print(idx,mode if mode=='finalchallenge' else x['card']['id'],r['result'],r['seconds'],','.join(r['codes']),r['evidence'].get('reason',''),flush=True)
