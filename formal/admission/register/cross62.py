# Post-exposure comparison; do not score as fresh review.
from pathlib import Path as P
from hashlib import sha256
import json,collections as C,re,datetime as D
import pyarrow as pa,pyarrow.parquet as pq
pa.set_cpu_count(1);pa.set_io_thread_count(1)
assert __debug__
g=P('proofs/register');p=P('proofs/repair');j=lambda f:json.loads((p/f).read_bytes());h=lambda b:sha256(b).hexdigest()
a=pq.read_table(g/'audit.parquet',columns=['id','codes','statement','kind'],use_threads=False).to_pylist();i={r['id']:r for r in a}
m=j('merge13.json');rep={r['id']:r for r in m['rows']};summary={}
for path,d in m['logs'].items():
 b=P(path.removeprefix('src/')).read_bytes();assert h(b)==d['source_sha'] and h(b[:d['bytes']])==d['prefix_sha']
assert {s for s,r in i.items() if r['kind']=='Lean' and 'L009'in r['codes']}=={s for s,r in rep.items() if s!=r['representative']}
for s,r in rep.items():
 t=r['representative'];assert rep[t]['representative']==t and i[s]['statement']==i[t]['statement'] and h(i[s]['statement'].encode())==r['statement_sha'] and rep[t]['semantic_sha']==r['semantic_sha']
summary['aliases']=[len(m['logs']),len(rep),len({r['representative'] for r in rep.values()})]
routes=j('routes14.json');assert len({r['id']for r in routes})==len(routes)==371
for code in ('L003','L004'):
 wanted={s for s,r in i.items() if r['kind']in ('Lean','Z3')and code in r['codes']};assert wanted=={r['id']for r in routes if r['code']==code};summary[code]=len(wanted)
print(summary)
months='stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia'.split()
def calc(t):
 if '\n'in t:
  x,y=map(int,re.findall('[0-9]+',t));delta=y-x;assert delta in (0,1,2)
  flags={k:delta==0 for k in 'Zunique cycle defeat diff doubled duplicate fixed floor overlap sat'.split()}
  flags.update({k:delta>1 for k in 'empty gap jump limit'.split()});flags.update({k:delta!=1 for k in 'compare out product reach sum'.split()});return flags
 if len(t.split())==3:
  d,m,y=t.split();w=len(y)!=4;flags={'year':w,'Zsame':w}
  if not w:
   try:a=D.date(int(y),months.index(m)+1,int(d))
   except ValueError:flags['calendar']=True
   else:flags.update(calendar=False,Zfuture=a.year<2000,weekday=a.weekday()!=0)
  return flags
 u=re.sub('[^()]','',t);a,b='(' in u,')' in u
 return dict(ZboundedL=a and not b,ZboundedR=b and not a,absentL=not a,absentR=not b,both=a and b,neither=not(a or b),void=not u,omitted=not(a and b),lists=not(a and b),omission=a!=b,balance=u not in ('','()'))
raw=lambda f:(p/(f+'14.jsonl')).read_bytes().splitlines();held=raw('held');originals=[];cache={};pdf=set();spots=set();c=C.Counter()
for line in held:
 src=json.loads(line);f=src['text'];assert re.fullmatch('intl/corpora/poland-treaty-series/acts/(?:DU|MP)/[0-9]+/[0-9]+.md',f)
 if f not in cache:
  cache[f]=(P('..')/f).read_bytes();u=src['pdf'];assert u['path']=='documents/'+src['eli']+'.pdf';assert h((P('../intl/corpora/poland-treaty-series')/u['path']).read_bytes())==u['sha256'];pdf.add(u['sha256'])
 b=cache[f];parts=[]
 for v in src['spans']:
  l,r=v['start'],v['end'];assert v['sha']==h(b) and 0<=l<r<=len(b) and h(b[l:r])==v['span'] and b[l:r]==v['token'].encode();spots.add((f,l,r));parts.append(v['token'])
 originals.append('\n'.join(parts));c[(src['type'],f)]+=1
summary['source']=[len(cache),len(pdf),len(spots),len(held),len(set(originals)),max(c.values())];print(summary['source'])
obs=j('observed14.json');seen=set();calls=C.defaultdict(set);loc=C.defaultdict(set);keys=list(map(json.loads,raw('key')));cnt=C.Counter();clean={}
for r,k in zip(map(json.loads,raw('blind')),keys,strict=True):
 s=r['id'];row=k['row'];t=r['text'];assert k['id']==s==h(held[row]+b'\0'+t.encode()) and s not in seen;seen.add(s)
 if k['edit']=='clean':assert originals[row]==t and row not in clean;clean[row]=t
 flags=calc(t);o=obs['cases'][s];assert flags==o['signs']==k['expect'] and set(flags)==set(o['calls']),(flags,o['signs'])
 for label,y in flags.items():
  term=o['calls'][label];assert obs['lean'][term] is y
  if label.startswith('Z'):assert obs['solver'][term] is y and obs['direct'][term] is y
  calls[label].add(term);loc[label].add(t);cnt[label]+=1
assert seen==obs['cases'].keys() and len(clean)==len(held)==270
summary.update(trials=len(seen),calls=sum(cnt.values()),typed=len(set.union(*calls.values())),by={k:[cnt[k],len(loc[k]),len(calls[k])]for k in sorted(cnt)})
assert all(len(calls[k])==j('score14.json')['stats'][k]['distinct'] for k in cnt)
print(summary['calls'],summary['typed'],sum(1 for k,v in calls.items()if len(v)<20));q=g/'cross62.new';q.write_text(json.dumps(summary,indent=1)+'\n');q.replace(g/'cross62.json')
