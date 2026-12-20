"""Artificial printed fragments. Labels for phrase identity only, not application."""
from grade import count,compatible
from identify import S,identify
import time,json

def controls():
 for tag,role,office,head,other in [
 ('v','V','parliament','A person is entitled to vote for Parliament if he or she has attained the age of','An elector is entitled to vote for Parliament if the elector is not less than'),
 ('r','R','national','An elector may be registered as a voter for the National Assembly if he has attained the age of','A person can seek registration as an elector for the National Assembly if at least'),
 ('c','C','national','A person is qualified to stand for the National Assembly if that person has attained the age of','A person is eligible to be elected to the National Assembly if at least'),
 ('p','C','president','A citizen is qualified for election as President if the citizen has attained the age of','A person is eligible for election as President if at least'),
 ('s','C','senate','A citizen is eligible to contest a seat in the Senate if the citizen has attained the age of','A citizen is qualified for election to the Senate if not less than')]:
  poll=' on the day of the poll.';nom=' on the day of nomination.';f=' on a specified date.'
  def word(h,n='eighteen',age=' years',end=poll):return h+' ['+n+']'+age+end
  def lab(c='poll',n=18):return [role,office,c,n]
  base=word(head);valid=word(other,'21',' years of age')
  yield tag,'equal',base,lab(),word(other,'18',' years of age'),lab()
  yield tag,'different age',base,lab(),valid,lab(n=21)
  yield tag,'clock',base,lab(),word(head,end=nom),lab('nomination')
  yield tag,'unbound date',base,lab(),word(head,end=f),lab('fixed')
  yield tag,'unsaid',base,lab(),word(head,end='.'),lab('unspecified')
  post={'parliament':'Parliament','national':'National Assembly','president':'President','senate':'Senate'}[office]
  yield tag,'office',base,lab(),base.replace(post,'House of Representatives'),[role,'reps','poll',18]
  yield tag,'exception',base,lab(),word(head,end=poll[:-1]+', except in a by-election.'),[]
  alt=('A person is entitled to vote' if role!='V' else 'A person can be registered as a voter')+' for the '+post+' if that person has attained the age of'
  yield tag,'action',base,lab(),word(alt),['V' if role!='V' else 'R',office,'poll',18]
  yield tag,'reversal',base,lab(),word(head.replace('has attained','has not attained')),[]
  yield tag,'scope',base,lab(),word(head,end=poll[:-1]+', or sixteen years in another case.'),[]
  yield tag,'report',base,lab(),'The following sentence is repealed: “'+base+'”',[]
  yield tag,'oblique',base,lab(),'The proposed rule is as follows: '+base,[]

def machine(text):
 a,rem=text.split('[');b,c=rem.split(']');return identify(dict(text=a+b+c,age=b,focus=(len(a),len(a+b))))
if __name__=='__main__':
 start=time.process_time();log=[]
 for tag,kind,u,a,v,b in controls():
  A,r=machine(u);B,s=machine(v)
  x=compatible(a,b);y=compatible(A,B)
  d=dict(group=tag,field=kind,left=u,right=v,labels=[a,b],output=[A,B],reason=[r,s],target=x,returned=y,exact=[a,b]==[A,B])
  log.append(d)
 for col in ('target','returned','exact'):print(col,count(z[col] for z in log))
 print(count(z['target']+'-'+z['returned'] for z in log));print('field errors',count(z['field'] for z in log if not z['exact']))
 with open(S/'artificial.json','x') as f:json.dump(log,f,indent=1)
 print('cpu',round(time.process_time()-start,6))
