import bench,json,collections
from pathlib import Path
from catalogue import root

def merge():
 key=lambda x:(x['task'],x['method'],x['n'],x['source'])
 d={key(x):x for f in ['curves','cvc','bv'] for x in map(json.loads,(root/(f+'.jsonl')).open())};assert set(d)==set(bench.matrix())
 by=collections.defaultdict(set);series=collections.defaultdict(list)
 for (t,m,n,s),v in d.items():
  if v['result'] in ['true','false']:by[t,n,s].add(v['result'])
  series[t,m,s].append([n,v['result'],v['cpu'],v['rss_kb']])
 assert all(len(a)==1 for a in by.values())
 print('agreement',len(by),collections.Counter(v['result'] for v in d.values()),round(sum(v['cpu'] for v in d.values()),3))
 rows=[]
 for (t,m,s),seq in series.items():
  seq.sort();ok=[i for i,r,c,k in seq if r in ('true','false','proved')];bad=[i for i,r,c,k in seq if i not in ok]
  if s=='gen' and bad:print(t,m,max(ok,default=0),min(bad),next(r for i,r,c,k in seq if i==min(bad)))
  rows.append(dict(task=t,method=m,source=s,max_ok=max(ok,default=None),first_limit=min(bad,default=None),n_answer_cpu_rssKiB=seq))
 (root/'series.json').write_text(json.dumps(rows,indent=1))
if __name__=='__main__':merge()
