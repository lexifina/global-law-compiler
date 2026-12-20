"""Audit of published voyage.md example. Do not treat physical staffing, law or eligibility as established."""
import hashlib,sys,json,itertools,collections,copy
from pathlib import Path as P
D=P('compose');sys.path.insert(0,str(D));from run import solve;from solve import cvc_check,evaluate
h=lambda f:hashlib.sha256(f.read_bytes()).hexdigest();f=D/'review5/ie.json';ie=json.load(open(f));assert len(ie['pp'])==8
files={g.name:h(g)for g in [*D.glob('*.py'),f] if g==f or g.stem in sys.modules or g.stem=="voyage"}
keys='forbidden staffing definition definition-duty priority'.split();trials=[];stats=collections.Counter()
def trial(x,k,params=None):
 p,allqs,bg,c=solve(x);assert bg['result']=='sat';qs={z['question'].kind.split(':')[1]:z for z in allqs if z['question'].kind.startswith('voyage:')};d={}
 for name,z in qs.items():
  assert not z['hit'] and z['verdict']=='UNKNOWN',(k,name,params,z['reason']);q=z['question'];fs=[p.bg[i][1]for i in z['background_indices']];r=z['positive'];assert z['negative']['result']=='sat',(k,name,params,z['negative']['result'],z['reason'])
  assert z['slice']['result']=='sat'
  if params:
   # Under e years; strictly over a years, strictly over d for first of pair. Permission and bar both feasible unless class empty.
   e,a,t=params;w=[e>a,e>max(a,t),e>a,e>t,e>0][keys.index(name)];stats['oracle']+=1;assert w==(r['result']=='sat'),(k,name,r)
   assert cvc_check(p,fs+[q.f])==r['result'];stats['second']+=1
  d[name]=dict(ans=r['result'],signal=z['signal'],reason=z['reason'],core=r.get('core',[]),controls={l:u['result']for l,u in z.items() if l.startswith(('live','without'))})
 trials.append(dict(test=k,params=params,obs=d));return p,qs
p,qs=trial(ie,'unedited',(18,16,16));assert list(qs)==keys
varset=set().union(*(p.vars(v['question'].f)for v in qs.values()));fs=[f for k,f,o in p.bg if p.vars(f)&varset];varset|=set().union(*(p.vars(f)for f in fs));assert len(varset)==len({v.measure for v in varset});print('vars',len(varset))
# Concrete independent cohort vectors, not just feasibility or impossible simultaneous exceptions.
# Exact birthdays and intervening values, crew class held otherwise constant, ports, vessel, medical routes.
for n,sea,reg,fish,local,ordinary in itertools.product([31,32,33,34,35,36],[0,1],[0,1],[0,1],[0,1],[0,1]):
 ship=(sea and reg or fish)and not(local and ordinary)
 for med in range(8):
  for available in [0,1]:
   for both in [0,1]:
    expected=[False]*5;young=n<36;allowed=ship and young and n>32 and not available;met=young and n>32 and both
    # 0: no certificate, 1: current, 2: lapsed, 3: expired at sea, 4: family, 5: urgency before call, 6: after, 7: wrong authority
    cleared=med in [1,3,4,5]or not(young and ship)
    expected=[allowed and cleared,allowed and cleared and met,allowed,met,young and ship and not allowed and cleared]
    data={'young person':young,'age boundary index':n,'ship':ship,'sea-going':sea,'registered locally':reg,'fishing boat on register':fish,'listed harbour craft within limit':local,'in ordinary occupation':ordinary,'in port and vacancy':True,'no worker over eighteen available':not available,'two in place of one':both,'qualifying certificate already delivered for this work':med in (1,2,3),'within twelve months from grant':med==1,'period expired during this voyage and voyage not ended':med==3,'only same family employed':med==4,'authorised by statutory officer or recognised person':med in (5,6),'urgency authorisation given':med in (5,6,7),'beyond first call after embarkation':med==6}
    env={v:n if v.measure=='age boundary index'else bool(data.get(v.measure,False))for v in varset}
    assert all(evaluate(p,f,env) for f in fs);assert [bool(evaluate(p,q['question'].f,env)) for q in qs.values()]==list(map(bool,expected));stats['vectors']+=1
# Cross vessel exceptions with travel class switches, age equality and medical routes. No permission from 2b, medical information independently supplied.
for n,m,c in itertools.product([31,32,33,35,36],range(128),range(5)):
 young=n<36;ship=True;cleared=c!=0 or not young
 carve=(m&1 or m&14==14 or (n>=32 and m&112==112))
 expected=[False,False,False,False,young and not carve and cleared]
 data={'young person':young,'ship':ship,'sea-going':True,'registered locally':True,'qualifying certificate already delivered for this work':c in (1,2),'within twelve months from grant':c==1,'period expired during this voyage and voyage not ended':c==2,'only same family employed':c==3,'authorised by statutory officer or recognised person':c==4,'urgency authorisation given':c==4}
 for i,t in enumerate(['mostly not steam','training or school','approved','supervised','fit on examination','qualifying trade','qualifying regulations satisfied']):data[t]=m>>i&1
 env={v:n if v.measure=='age boundary index'else bool(data.get(v.measure,False))for v in varset}
 assert all(evaluate(p,f,env)for f in fs);assert [bool(evaluate(p,q['question'].f,env))for q in qs.values()]==expected,(n,m,c);stats['exceptions']+=1
for e,a,t in itertools.product([16,17,18,19],[15,16,17],[16,18,19]):
 x=copy.deepcopy(ie);r=x['pp'];r[2]['text']=r[2]['text'].replace('sixteen years may',f'{a} years may').replace('sixteen years shall',f'{t} years shall');r[5]['text']=r[5]['text'].replace('eighteen years;',f'{e} years;')
 p,qs=trial(x,'cut',(e,a,t));assert list(qs)==keys
for k in ('cc','sig','official_url','in_force_from','date_enacted','clause','interval','reversed','language','act_id','identity','lang','leafdate','title'):
 x=copy.deepcopy(ie);
 if k=='interval':x['pp'][2]['in_force_from']='1938-01-01'
 elif k=='reversed':
  for j in [2,3,5,7]:x['pp'][j].update(in_force_from='1940-01-01',in_force_to='1939-01-01')
 elif k=='clause':x['pp'][2]['prov_id']=x['pp'][2]['prov_id'].split('#')[0]+'#sec:4A'
 elif k=='leafdate':x['pp'][0]['date_enacted']='1966-01-01'
 elif k=='identity':x['pp'][2]['act_id']='other'
 else:x[k]={'cc':'uk','language':'fr','in_force_from':'1999-01-01','date_enacted':'1928-01-01'}.get(k,'other')
 trial(x,k)
for i,u,v in [(2,'over the age','under the age'),(3,'after the young','before the young'),(5,'a person','a resident'),(7,'sixteen','seventeen')]:
 x=copy.deepcopy(ie);p=x['pp'][i];assert u in p['text'];p['text']=p['text'].replace(u,v,1);trial(x,'text'+str(i))
print(stats,'residual paths',[x['test'] for x in trials[37:]if x['obs']]);print('tighter staffing without signal',sum(t['obs']['staffing']['ans']=='unsat'and not t['obs']['staffing']['signal'] and t['obs']['definition']['ans']=='sat'for t in trials[1:37]));P(__file__).with_suffix('.json').write_text(json.dumps(dict(files=files,stats=stats,trials=trials)))

print('signals by kind',collections.Counter(name for t in trials for name,val in t['obs'].items() if val['signal']));print('unbound metadata', [k for k in ie.keys() if k not in solve(ie)[0].meta])
