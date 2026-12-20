from run import *
from baseline import script

def fixture(q='two thirds',seats='three'):
 return dict(lang='en',title='Example',pp=[dict(text='The Board shall consist of— (a) the Chairperson; (b) a representative of the Minister; and (c) '+seats+' directors.',prov_id='c.4'),dict(text='The quorum at a meeting of the Board shall be '+q+'.',prov_id='c.31')])
if __name__=='__main__':
 for n,h in [('two thirds',False),('six',True),('four',False),('the chairperson and five other members',True),('a majority',False)]:
  p,rows,_,_=solve(fixture(n));z,=rows;print(n,z['signal'],z['positive'].get('story',z['positive'].get('core')),z.get('cvc5'))
  assert z['signal']==h and not z['hit'] and z['verdict']=='UNKNOWN' and script(p,z['question'])[2]=='?'
  if n=='two thirds':
   q=z['question'];s=Engine(p);v=next(v for v in p.vars(q.f) if v.measure=='members present');
   for i in (3,4):
    a=p.atom(p.span('c.31'),'test',v,'=',i);assert s.check(s.all,q.test+[('probe',a)])['result']==('sat' if i==4 else 'unsat')
 for t in ['Members of the committee for appointments to the Board','The Board']:
  a=fixture('six');v=a['pp'][0];v['text']=v['text'].replace('The Board',t)
  if t.startswith('The'):v['text']=v['text'].replace('(b)','(aa) a member; (b)')
  assert not solve(a)[1]
