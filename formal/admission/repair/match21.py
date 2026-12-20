from receipts import *
import pyarrow.parquet as pq
from read21 import read as scan
from groups16 import groups
ST=Path('../../kit/formal/study.parquet')
P='fbf43300896feabb6ddb9b8fb8aae667ed86976d6ff43d88f63d7d8db6aea8be'
ms={v['id']:v for v in map(json.loads,gzip.open('map21.gz'))}
rs={v['key']:v['ref'] for v in map(json.loads,gzip.open('refs21.gz'))}
src={v['key']:v for v in map(json.loads,gzip.open('src21.gz'))}; reads={v['source']['sha256']:v for v in map(json.loads,gzip.open('read21.gz'))}
seats={x['sha']:x for x in json.load(open('read18.json')).values()if x['unit']!='tenths of percent'}
need(H(ST.read_bytes())==P and set(reads)==set(src),'pin')
def addr(ds):
 for d in ds:
  sh=d['sha'];v=reads[sh];b=v['text'].encode();r=anchor(d,b);need(b==held(d['file']),'file drift');need(scan(src[sh])==v,'fields drift')
def facts(d,k,outside=False):
 a=[]
 for j,v in enumerate(reads[d['sha']]['fields']):
  x,y=v['start_byte'],v['end_byte'];
  if v['role']==k and ((x==0 and y<=d['start'])if outside else d['start']<=x<y<=d['end']):a.append(dict(ordinal=j,value=v['value'],start=x,end=y,span=v['span']))
 return a

def band(d,r):
 sh=d['sha'];t=seats[sh];need(d['file']==t['file'],'table');b=held(d['file']);a=[]
 for j,row in enumerate(t['rows']):
  if not d['start']<=row['start']<row['end']<=d['end']:continue
  for v in [row,*row['atoms']]:need(H(b[v['start']:v['end']])==v['span'],'table bytes')
  n=[u['n']for u in row['atoms']];z=row['role']
  if z not in ('closed','below','through'):continue
  lo,hi=n[:2] if z=='closed' else [1,n[0]-int(z=='below')];a.append(([lo,hi],j,row))
 candidates=[(x,y)for x,y in zip(a,a[1:])if y[1]==x[1]+1 and [x[0],y[0]]==r['rows']]
 need(len(candidates)==1,'table conflict');return candidates[0]

def bind(q):
 a,b=q['doc'],q['second'];r=q['rules'];k=q['template'];p=[a,b]if b else[a];lo,hi=q['domain']
 if k=='bands':
  need(not b and q['unit']=='resident','unit');return 'adjacent literal bounds; conditional population >=1',band(a,r)
 need(b,'pair')
 if k=='chain':
  need(q['unit']=='direction'and a['cc']==b['cc']and a['act_id']==b['act_id']and r['nodes']==dict(A='b_pin',B='a_pin',a_pin='live',b_pin='live'),'scope')
  f=[]
  for x,y in [(a,b),(b,a)]:
   h=facts(y,'list',True);need(len(h)==1,'heading');g=[z for z in facts(x,'reference')if z['value'][1]==h[0]['value']];need(g,'citation');f.append(dict(to=h,refs=g))
  return 'two target labels in same-act references; not semantic dependence, paragraph resolution or operation',f
 need(k in ('clocks','limits','impossible','outcomes') and q['unit']=='hour' and lo==0,'scenario not printed')
 if k=='limits':need(r['mode']=='either','mode');values=[r[i][0][1]for i in 'ab'];need(all(r[i]==[[0,n]]for i,n in zip('ab',values)),'range')
 if k=='clocks':
  need(all(r[i]['period']=='hour'for i in 'ab'),'period');values=[r[i]['amount']for i in 'ab']
 if k=='impossible':
  x,y=r['rows'];need(x[0]==lo and y[1]==hi,'range');values=[x[1],y[0]-1]
 if k=='outcomes':
  need(len(r['rows'])==4,'classifications');values=[]
  for x,y in (r['rows'][:2],r['rows'][2:]):
   n=x['when'][1];need(x['answer']=='within'and y['answer']=='over'and x['when']==[lo,n] and y['when']==[n+1,hi],'classification');values.append(n)
 out=[]
 for d,n in zip(p,values,strict=True):
  matches=[u for u in facts(d,'quantity') if u['value']==dict(n=n,unit='h')];need(matches,'hour conflict');out.append(dict(n=n,occurrences=matches))
 return 'both printed hour amounts only; scope, cap, ranking, start and exclusions unverified',out
def items():
 g=groups();mine={l.split()[0]for l in open('held21.locks')};records={i:q for ps,i,q,_ in targets()if ps[0]=='kit/formal/study.parquet'};seen=set()
 for pos,x in enumerate(pq.read_table(ST,columns=['split','locked'],use_threads=False).to_pylist()):
  j=json.loads(x['locked']);q=j['question'];i='kit:'+j['receipt'];need(g[i]in mine and i not in seen and q==records[i],'join');seen.add(i);m=ms[i];ds=[d for d in (q['doc'],q['second']) if d]
  data=dict(id=i,pos=pos,template=q['template'],split=x['split'],keys=m.get('keys',[]));
  if 'reason'in m or any(z['sha']not in reads for z in ds):data.update(reason='source scope')
  else:
   need([rs[k]for k in m['keys']]==original(q),'backlink');addr(ds)
   if x['split']!='held':data.update(reason='planted variant')
   else:
    try:l,a=bind(q);data.update(basis=l,items=a)
    except Reject as e:data.update(reason=str(e))
  yield data,q
 need(seen==ms.keys()==records.keys()and len(seen)==309,'coverage')
if __name__=='__main__':
 a=[x for x,q in items()];print(collections.Counter(x.get('reason',x['template'])for x in a));
 if sys.argv[1:]==['emit']:write('match21.gz',a)
 need(json.loads(json.dumps(a))==list(map(json.loads,gzip.open('match21.gz'))),'drift')
