"""Exact plain evaluation over integer kits in the frozen register, beyond L017.
Not a second reading. No linking, holdings, packet inspection or labels as inputs.
"""
from plain import *
if not __debug__:raise RuntimeError('enable checks')

def reduce(t,d,r):
 lo,hi=ints(d);need(lo<=hi,'box');B={lo,hi+1}
 def cell(z):
  i,j=ints(z);need(i<=j,'cell')
  for v in [i,j+1]:
   if lo<v<=hi:B.add(v)
  return lambda x:i<=x<=j
 def table(c):return [cell(z)for z in c]
 def active(c,x):return any(f(x)for f in c)
 if t in ('bands','impossible'):
  need(set(r)=={'rows'},t);c=table(r['rows']);n=len(c);need(n>0,t)
  want=1 if t=='bands'else n
  def test(x):return (sum(f(x)for f in c)==want)==(t=='impossible')
 elif t in ('clocks','limits','countries'):
  def side(z):
   if t!='clocks':return table(z)
   need(set(z)==set('start amount period include_first excluded_hours'.split()) and type(z['include_first'])is bool,'clock')
   a,n,h=ints([z['start'],z['amount'],z['excluded_hours']]);need(n>=0 and h>=0,'negative')
   if z['period']=='hour':end=a+n+h
   else:
    need(z['period']=='day','period');end=24*(a//24+n+int(not z['include_first']))+h-1
   return [cell([a,end])]
  need(set(r)==({'a','b'}if t=='clocks'else {'a','b','mode'}),'keys')
  u,v=map(side,[r['a'],r['b']]);allowed={'either':{1,2},'both':{3},'neither':{0},'a_only':{1}}[r.get('mode','either')]
  def test(x):return int(active(u,x))+2*int(active(v,x)) in allowed
 elif t=='circle':
  need(set(r)=={'steps'}and r['steps'],t);steps=[]
  for z in r['steps']:
   need(set(z)=={'yes','no','otherwise'}and z['otherwise']in ('copy','invert'),t)
   steps.append(table(z['yes']+z['no']))
  # Composition constant iff any step overrides. Otherwise a permutation on two points.
  # Exactly one fixed point iff constant; both 0 and 2 are hits.
  def test(x):return not any(active(f,x)for f in steps)
 elif t=='power':
  need(set(r)=={'acts','grants'},t)
  def events(z):
   need(all(set(d)=={'actor','when'}for d in z),t);return [(d['actor'],cell(d['when']))for d in z]
  u,v=events(r['acts']),events(r['grants'])
  def test(x):return any(f(x)and not any(a==b and g(x)for b,g in v) for a,f in u)
 elif t=='outcomes':
  need(set(r)=={'order','rows'}and all(set(z)=={'answer','when','rank'}for z in r['rows']),t)
  rows=[(cell(z['when']),z['rank'],z['answer'])for z in r['rows']]
  def test(x):
   choices={}
   for f,rank,label in rows:
    if f(x):choices.setdefault(tuple(rank),set()).add(label)
   return bool(choices)and len(choices[max(choices)])>1
 else:
  need(t=='chain'and set(r)=={'nodes','entries'}and all(set(z)=={'to','when'}for z in r['entries']),t)
  def outcome(node):
   for _ in range(len(r['nodes'])+1):
    if node not in r['nodes']:
     need(node in ('live','dead','unknown'),'terminal');return node=='dead'
    node=r['nodes'][node]
   return True
  edges=[(cell(z['when']),outcome(z['to']))for z in r['entries']]
  def test(x):
   y,=[v for f,v in edges if f(x)];return y
 b=sorted(B);return [[i,j-1,test(i)]for i,j in zip(b,b[1:])]

def verify(row):
 t=row['family'].split(':')[1];s=row['statement'];d,r=json.loads(s);partition=reduce(t,d,r);hits=[(i,j)for i,j,b in partition if b]
 sat=bool(hits);status='sat'if sat else'unsat';answer=sat!=(t=='impossible')
 e=json.loads(row['evidence']);q=e['record']['question'];a=e['attack'];y=e['lift'];i=row['id']
 need(t==q['template']and [d,r]==[q['domain'],q['rules']]and i=='kit:'+a['receipt']== 'kit:'+y['receipt'],'joins')
 need(status==a['both']==y['second']==y['fixed']and a['global_hit']is answer,'status')
 need(a['opposite']==('sat'if len(hits)<len(partition)else'unsat'),'opposite')
 need(a['example']is None if not sat else any(i<=a['example']<=j for i,j in hits),'model')
 return dict(id=i,family=row['family'],statement_sha=H(s.encode()),prior_L017=a['trivial'],query=status,reported=answer,cells=partition)
if __name__=='__main__':
 rr=[verify(r)for r in rows()if r['family'].startswith('kit:')];need(len(rr)==len(set(r['id']for r in rr))==8766,'count')
 if sys.argv[1:]==['write']:need(not Path('cells.gz').exists(),'immutable');write('cells.gz',rr)
 need(rr==list(map(json.loads,gzip.open('cells.gz'))),'replay')
 print(collections.Counter(r['family']for r in rr if not r['prior_L017']),collections.Counter((r['prior_L017'],r['query'])for r in rr),sum(len(r['cells'])for r in rr))
