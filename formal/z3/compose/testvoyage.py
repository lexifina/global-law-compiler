from run import *
from copy import deepcopy
ie=json.load(open('review5/ie.json'))
def edit(n,*pairs):
 a=deepcopy(ie);x=a['pp'][n]
 for t,r in pairs:assert t in x['text'];x['text']=x['text'].replace(t,r,1)
 return a
def trial(a,expect):
 p,rows,b,ct=solve(a);assert b['result']=='sat'
 selected=[z for z in rows if z['question'].kind.startswith('voyage:')]
 if expect is None:assert not selected;return
 for item in [*p.rules.values(),*p.atoms.values()]:
  s=item.source;assert s.words.encode()==p.text[s.clause].encode()[s.start:s.end]
 allk=['forbidden','staffing','definition','definition-duty','priority']
 assert allk==[z['question'].kind[7:]for z in selected]
 assert [k for k,z in zip(allk,selected) if z['signal']]==expect
 for z in selected:
  assert not z['hit'] and z['verdict']=='UNKNOWN' and z['negative']['result']=='sat'
  if z['signal']:assert z['without_definition0']['result']=='sat' and z['cvc5']['positive']=='unsat'
 return p,selected

def test():
 for i in range(8):
  a=deepcopy(ie);a['pp'].pop(i);trial(a,None)
 for i,u,w in [(2,'two young','three young'),(2,'in any port','in a foreign port'),(3,'after','before'),(3,'twelve months','six months'),(5,'means a person','includes a person'),(7,'sixteen years','ten years')]:trial(edit(i,(u,w)),None)
 a=deepcopy(ie);a['pp'][3]['in_force_to']='1934-01-01';trial(a,None)
 for k in ['cc','date_enacted','official_url','prov_id','act_id','reversed']:
  a=deepcopy(ie)
  if k=='reversed':
   for x in a['pp']:x.update(in_force_from='1940-01-01',in_force_to='1939-01-01')
  elif k in ('prov_id','act_id'):a['pp'][2][k]+='A'
  else:a[k]='changed'
  trial(a,None)
 for n in range(15,21):
  lo=['definition','definition-duty'] if n<=16 else []
  a=edit(5,('eighteen years;',f'{n} years;'));p,z=trial(a,lo)
  assert len(lo)==0 or z[0]['reason']=='unsupported premise or vacuity'
  if n==17:
   assert 'strictly between 16 and 17' in z[0]['positive']['story']
   assert not any(w['signal']for w in solve(a)[1])
  trial(edit(2,('sixteen years may',f'{n} years may')),['definition'] if n>=18 else [])
  trial(edit(2,('sixteen years shall',f'{n} years shall')),['definition-duty'] if n>=18 else [])
 p,zs=trial(ie,[])
 for z in zs:
  assert all(z[k]['result']=='sat' for k in z if k.startswith(('live','without_','positive')))
  q=z['question'];fs=[p.bg[i][1]for i in z['background_indices']]
  assert cvc_check(p,fs+[q.f])==cvc_check(p,fs+[NOT(q.f)])=='sat'
 print('original 5 paths (+/- cvc5), 18 numeric twins and 21 vetoes')
 # Independent oracle on each certificate and priority branch cross a fixed age/registration/worker profile.
 q=zs[0]['question'];vs=p.vars(q.f);w=zs[-1]['question'];allv=vs|p.vars(w.f)
 cases=0
 for D,T,E,O,U,P,F in itertools.product([False,True],repeat=7):
  for school,approved,supervised,other,trade,exam,regulated,port in itertools.product([False,True],repeat=8):
   data={'young person':True,'ship':True,'in port and vacancy':port,'no worker over eighteen available':True,'age boundary index':34,
    'qualifying certificate already delivered for this work':D,'within twelve months from grant':T,'period expired during this voyage and voyage not ended':E,
    'authorised by statutory officer or recognised person':O,'urgency authorisation given':U,'beyond first call after embarkation':P,'only same family employed':F,
    'training or school':school,'approved':approved,'supervised':supervised,'mostly not steam':other,'qualifying trade':trade,'fit on examination':exam,'qualifying regulations satisfied':regulated}
   env={v:data[v.measure]for v in allv}
   blocked=not F and (not D or (not T and not E)) and (P or not O or not U)
   ban=not (port or other or approved and supervised and school or trade and exam and regulated)
   assert evaluate(p,q.f,env)==(port and not blocked) and evaluate(p,w.f,env)==(ban and not blocked)
   cases+=1
 print(cases,'truth vectors agree (two paths)')
if __name__=='__main__':test()
