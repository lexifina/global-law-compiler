from run import *
from schedule import words

def fixture(*texts):
 ids=['1','11','21','31','41'][:len(texts)]
 return dict(lang='en',schedule=ids,pp=[dict(prov_id=k,text='§'+k+' [gb]: person '+text)for k,text in zip(ids,texts,strict=True)])
def check(a,k,want):
 p,rows,_,_=solve(a);rr=[z for z in rows if z['question'].kind==k];assert len(rr)==1,(k,p.metrics(),p.drop,len(rr))
 z=rr[0];assert z['hit']==want and z['signal']==want and z['verdict']!='UNKNOWN',(k,z)
 return z

def core():
 a=fixture('must apply if age > 20 years','must apply if age = 0 years')
 p=extract(a);r1,r2=p.rules.values();i=r2.guard
 q=Ask('fake',[(r1.source.label(),r1.guard),(r2.source.label(),AND(i,NOT(i)))],'unsat',[],list(p.rules),[])
 z=Engine(p).answer(q);assert z['positive']['support']==['11'] and z['reason']=='single provision core' and not z['signal']

def main():
 core();i=0
 start='must apply if resident';stop='must not apply if resident'
 assert check(fixture(start,stop),'duties',True)['positive']['result']=='sat'
 for target in ('; subject to §11','; notwithstanding §11'):
  a=fixture(start+target,stop)
  z,=[z for z in solve(a)[1]if z['question'].kind=='duties'];assert z['verdict']=='UNKNOWN' and not z['signal']
  check(a,'shadow',True)
 a=fixture(start+'; subject to §11',stop+'; subject to §21','may apply if employed')
 # Unprioritised pairs can still conflict. A suppressed intermediate branch cannot suppress its own subordinate.
 p,rows,_,_=solve(a);d=[z for z in rows if z['question'].kind=='duties'];assert len(d)==1 and d[0]['verdict']=='unsat' and not any(z['signal']for z in rows)
 a=fixture(start+'; requires §11','condition apply if age >= 18 years; unless employed',stop+' and employed')
 check(a,'duties',False)
 a=fixture(start+'; except §11','exception apply if resident; unless employed',stop+' and employed')
 check(a,'duties',True);check(a,'swallowed',False)
 for t in ['age >= 18 years','age >= 18 years and qualified']:
  check(fixture('means qualified if age < 18 years','must file if qualified and '+t),'definition',True)
 for texts in [(start+'; subject to §11',stop+'; subject to §1'),(start+'; result capacity >= 1 seats',stop+' and capacity = 0 seats'),(start+'; result capacity < 0 seats',stop),
   (start,stop+'; result capacity > 3 seats'),(start,stop,'field apply if resident; result capacity > 1 seats'),(start+'; requires §21',stop,'condition apply if resident; result capacity > 5 seats'),
   (start+'; requires §21',stop,'condition apply if resident; notwithstanding §1'),(start,stop,'person must x if employed if resident'),(start,stop+'; subject to §3'),
   (start,stop+' and date = 2024-02-30'),(start,stop+'; unless qualified'),(start,stop,'means qualified if employed; unless employed'),
   (start,stop,'means qualified if employed; requires §31','condition qualified if resident'),(start,stop,'means qualified if qualified'),
   (start+'; subject to §11','may grant if resident',stop),(start,stop,'means qualified if age = 1 years','means qualified if age = 2 years')]:
  reject(fixture(*texts));i+=1
 for k,v in [('in_force_from','2020-01-01'),('in_force_to','2020-05-28'),('act_id','alien')]:
  a=fixture(start,stop);a['pp'][0][k]=v;reject(a);i+=1
 a=fixture(start,stop);a['schedule'].append('missing');reject(a);i+=1
 a=fixture(start,stop);a['in_force_from']='2021-01-01';reject(a);i+=1
 for l,w in words.items():
  a=fixture(start,stop);a['lang']=l
  for v,k in zip(a['pp'],['must','must-not']):v['text']=v['text'].split('person')[0]+'person '+w[k]+' apply '+w['if']+' '+w['resident']
  check(a,'duties',True)
 print('core 1/11; priority, unless, definition; rejected schedules',i,'languages',len(words))

def reject(a):
 d=run(a);assert d['status']=='UNKNOWN' and not any(z['signal'] or z['hit'] or z['verdict']!='UNKNOWN' for z in d['questions']),a
if __name__=='__main__':main()
