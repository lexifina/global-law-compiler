"""Private cross-act pressure tests on conditional same-day scopes. No ledger admissions."""
import collections, itertools, json, sys, os
from pathlib import Path
import pyarrow as pa,pyarrow.parquet as pq
from strong import ask,digest,validate
pa.set_cpu_count(1);pa.set_io_thread_count(1)
def j(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def groups(root):
 rows=collections.defaultdict(list)
 for p in sorted(Path(root).glob('*/rules.parquet')):
  if p.parent.name.endswith('pending') or not (p.parent/'done.json').exists():continue
  d=json.loads((p.parent/'done.json').read_text());rules={}
  for b in pq.ParquetFile(p).iter_batches(use_threads=False):
   for r in b.to_pylist():
    if r['kind']=='rule':rules[r['act'],r['op']]=json.loads(r['payload']);continue
    if r['kind']!='join':continue
    u=json.loads(r['payload']);k=u['links'][0][0];z=rules[r['act'],k];validate(z);src=z['source'];assert src['act']==r['act'] and src['collection']==d['path']
    frame,who,place,day,what=u['args']['group'];assert (frame,place,day)==('text','instrument','case-day')
    g=tuple(src[a] for a in ['cc','collection','level','lang'])+(who,what)
    rows[g].append((src['act'],k,u,z))
 return rows

def pairs(group):
 # A star suffices for equal effect controls, plus both-mode pair if present.
 seen=set();by={}
 for a,k,u,r in group:by.setdefault((a,u['args']['mode']),(a,k,u,r))
 reps=list(by.values())
 for left in reps:
  a=left[0];modes=set()
  for right in reps:
   b=right[0];mode=right[2]['args']['mode']
   if b==a or mode in modes:continue
   modes.add(mode);pair=tuple(sorted((x[0],x[2]['args']['mode']) for x in (left,right)))
   if pair in seen:continue
   seen.add(pair)
   # Explicit validity intervals when present must not be disjoint.
   (s1,e1),(s2,e2)=[x[3]['source']['valid'] for x in (left,right)]
   if s1 and e2 and s1>=e2 or s2 and e1 and s2>=e1:continue
   yield left,right

def link(root='run1',out='linked'):
 target=Path(out);target.mkdir(exist_ok=True);w=collections.defaultdict(list);keys=set();c=collections.Counter()
 for g,group in groups(root).items():
  cc,path,level,lang,who,what=g
  for (a,i,u,r),(b,h,v,s) in pairs(group):
   args=dict(left=[1,1],right=[1,1],a=u['args']['mode'],b=v['args']['mode']);result=ask('F','clash',**args);st=result['status'];c[st]+=1
   keys.update([(path,a,i),(path,b,h)])
   q=dict(kind='F',op='clash',status=st,args=args,links=[[actor,*l] for actor,z in [(a,u),(b,v)] for l in z['links']],answer=result,who=who,what=what,assumption='1 = one identical qualifying actor and event, same day, same place, no exceptions, rules survive precedence. Review all assumptions; these may be different bodies.',rules=[r,s]);w[path].append(dict(act=a,kind='F',op='clash',status=st,payload=j(q)))
 for path,v in w.items():
  d=target/digest(path)[:20];d.mkdir(exist_ok=True);p=d/'rules.parquet';tmp=d/'rules.new'
  pq.write_table(pa.Table.from_pylist(v),tmp,compression='zstd');os.replace(tmp,p)
  s=dict(release='p2',path=path,cc=json.loads(v[0]['payload'])['rules'][0]['source']['cc'],counts=dict(kind_F=len(v),asked_provisions=len([x for x in keys if x[0]==path]),**collections.Counter(x['status'] for x in v)))
  t=d/'done.new';t.write_text(j(s));os.replace(t,d/'done.json')
 print('collections',len(w),'unique provisions',len(keys),dict(c))
if __name__=='__main__':link(*sys.argv[1:])
