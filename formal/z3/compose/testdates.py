from dates import *
from run import solve,cvc_check,extract,Engine
from copy import deepcopy
raw=json.load(open('review6/fm.json'))
def twin(vals):
 a=deepcopy(raw)
 for i,ns in vals.items():
  v=a['pp'][i];it=iter(ns);v['text']=pattern.sub(lambda m:str(next(it)),v['text'])
 return a

def test(a,full=False):
 p=extract(a);eng=Engine(p);ns={j:[int(m[0])for m in pattern.finditer(a['pp'][j]['text'])]for j in slots}
 for atom in p.atoms.values():
  s=atom.source;assert p.text[s.clause].encode()[s.start:s.end]==s.words.encode()
 qs=list(asks(p));assert len(qs)==10 and eng.background['result']=='sat'
 for i,q in enumerate(qs):
  z=eng.answer(q);n=ns[1][2*(i//5)];lead=(ns[6]+ns[9]+ns[10]+ns[19])[i%5]
  assert all(z['live'+str(k)]['result']=='sat'for k in range(4))
  assert z['verdict']=='UNKNOWN' and not z['hit']
  f=[p.bg[j][1] for j in z['background_indices']]
  assert z['negative']['result']==cvc_check(p,f+[NOT(q.f)])=='sat'
  assert z['positive']['result']==cvc_check(p,f+[q.f])==('unsat' if n+3<lead else 'sat')
  assert z['signal']==(n+3<lead)
  if z['signal']:
   assert z['core_recheck']=='unsat' and set(z['positive']['core_ids'])=={'t0','t1','t2','t3'}
   assert len(z['positive']['support'])==2
   assert z['cvc5']=={k:z[k]['result'] for k in ('slice','positive','negative','live0','live1','live2','live3')}
  assert cvc_check(p,f+[q.controls[3][1]])=='sat'
  def val(word):return next(v for k,v in z['live3']['values'].items() if word in json.loads(k)[1])
  w=val('receipt weekday');t=val(' — ');end=val('actual election')
  assert 1<=w<=7 and val('initially')==n and val('notification received') and val('applies')
  assert end==n+{6:3,0:2}.get((n+w)%7,0) and t>=0 and t+lead>end
  if not full:continue
  vars=p.vars(q.f)
  def var(key):return next(x for x in vars if key in x.measure)
  # Independent real calendar, 3 week ranges incl year/leap boundaries.
  for start in [datetime.date(2003,1,1),datetime.date(2004,2,26),datetime.date(2018,12,26)]:
   for w in range(7):
    r=start+datetime.timedelta(w);d=r+datetime.timedelta(n)
    if d.weekday()>=5:
     while d.weekday()!=1:d+=datetime.timedelta(1)
    env={x:True for x in vars};env[var('receipt weekday')]=r.isoweekday();env[var('initially')]=n;env[var('actual election')]=(d-r).days
    for delta in (-1,0,1):
     env[var('actual election')]=(d-r).days+delta
     for t in (-1,0,(d-r).days-lead,(d-r).days-lead+1):
      env[var(' — ')]=t
      assert evaluate(p,q.f,env)==(delta==0 and 0<=t and r+datetime.timedelta(t+lead)<=d)
    env[var('actual election')]=(d-r).days
    env[var(' — ')]=max(0,(d-r).days-lead+1)
    assert evaluate(p,q.controls[3][1],env) and not evaluate(p,q.f,env)
 if full:print('2520 trial valuations')
if __name__=='__main__':
 test(raw,True)
 for k in (1,9,10,14,27,29,30,41,42,44,45,49,50,51,52,53,54,56,57,58,59,60,61,99,100,999):
  test(twin({1:[k,20,60,20],6:[k],9:[min(999,k+3)],10:[min(999,k+4)],19:[60,k]}),True)
 for key in slots:
  for k,v in [('text',' changed'),('prov_id','x'),('in_force_to','1999-01-01'),('act_id','x')]:
   b=deepcopy(raw);item=b['pp'][key];item[k]=(item[k]or'')+v;assert not hasattr(extract(b),'special')
 for k in ('official_url','title','cc','date_enacted','status'):
  b=dict(raw);b[k]+='x';assert not hasattr(extract(b),'special')
 for n in ['0','1000','060','', '-2','1,000']:
  b=deepcopy(raw);v=b['pp'][19];v['text']=v['text'].replace('60 days',n+' days');assert not hasattr(extract(b),'special')
 print('27 calendar runs × 10 primary and negated incl cvc5; 68040 valuations + 5670 live violations; 31 scope/format vetoes')
