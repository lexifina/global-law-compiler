from pathlib import Path as P
import json,gzip,hashlib,re,collections
base=P('proofs/register')
def inputs():
 import pyarrow.parquet as pq
 p='kit/formal/study.parquet'
 for row in pq.read_table(p,use_threads=False).to_pylist(): yield p,json.loads(row['locked'])
 for p in sorted(P('waves').glob('w*/**/*')):
  if not p.is_file() or p.name=='NOTES.md.lock' or '/formal/' not in str(p) and not re.search(r'(locks|trace.gz|locks.gz|paired/[^/]+.lock)$',str(p)):continue
  if not re.search(r'((trace|proofs|locks?)\.gz|\.locks?)$',str(p)):continue
  for line in (gzip.open(p) if p.suffix=='.gz' else p.open() if p.suffix==".locks" else [p.read_text()]):
   try:
    r=json.loads(line);r=next((i for i in r if isinstance(i,dict) and "kind"in i),{}) if type(r)==list else r;r=r.get('lock',r)
    if r.get('kind')=='z3':yield str(p),r
   except Exception as e: print(p,e);break
if __name__=='__main__':
 d={};cnt=collections.Counter()
 for p,r in inputs():
  k=r['receipt'];q=r['question'];cnt[p.split('/')[1],q['template']]+=1
  if k not in d:d[k]=[[],r]
  d[k][0].append(p)
 print(len(d),cnt)
 with gzip.open(base/'records.gz','wt')as f:
  for item in d.values(): print(json.dumps(item,separators=(',',':')),file=f)
 for t in sorted(set(k[1] for k in cnt)):
  q=next(r['question'] for _,r in d.values()if r['question']['template']==t);print(t,str(q['rules'])[:120])
 print(q.keys())
