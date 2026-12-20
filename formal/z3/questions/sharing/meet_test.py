from meet import *
from pathlib import Path
import random,hashlib,collections,resource,sys
S=Path('sharing')
rand=random.Random(1673551)
def base():
 def one(n):
  return dict(event=dict(zip(fields,'XY area1 person1 vote national poll round2 completedYears 2026-04-01'.split())),version='v1',range=['2020-01-01','2026-04-01'],clock='2026-03-31',threshold=n,feb29='mar',years=[1900,2026],guard={'all':{'eligible':True,'displaces':False},'unless':[{'all':{'exempt':True},'unless':[{'all':{'restored':True},'unless':[]}]}]})
 return dict(left=one(18),right=one(21),birthMD=[4,1],facts=dict(zip(flags,[True,True,True,False,False,False])),kind='stipulated:compare_inclusive_cutoffs')

def cases():
 d='conditional difference';e='equal here';r='not comparable';u='unknown'
 q=base();yield 'base',q,d,2005
 for f in fields:
  q=base();q['left']['event'][f]='other' if f!='testday' else '2026-03-31'
  yield f,q,r if f!='unit' else u,None
 for f in ('country','actor','action','trigger','occasion'):
  q=base();q['right']['event'][f]='unspecified';yield 'unset'+f,q,u,None
 q=base();q['left']['range'][0]='2026-04-01';yield 'start',q,d,2005
 q=base();q['left']['range'][1]='2026-03-31';yield 'ended',q,r,None
 q=base();q['facts']['exempt']=True;yield 'except',q,r,None
 q=base();q['facts'].update(exempt=True,restored=True);yield 'restored',q,d,2005
 q=base();q['facts']['displaces']=True;yield 'priority',q,r,None
 q=base();q['right']['guard']['all']['selected']=False;yield 'scope',q,r,None
 q=base();q['birthMD']=[2,29];q['left']['clock']='2026-02-28';q['right'].update(threshold=18,clock='2026-02-28',feb29='feb');yield 'leap',q,d,2008
 q=base();q['birthMD']=[2,29];yield 'one leap day',q,d,2008
 q=base();q['birthMD']=[2,29];q['left']['years']=[1900,1900];yield 'century',q,r,None
 q=base();q['right']['threshold']=18;yield 'same',q,e,None
 q=base();q['right']['threshold']=18;q['right']['clock']='2026-04-01';yield 'one day',q,d,2008
 q=base();q['right']['years'][1]=2004;yield 'common older',q,e,None
 q=base();q['right']['years']=[2026,2050];yield 'unborn',q,r,None
 q=base();q['birthMD']=[2,30];yield 'bad day',q,u,None
 q=base();q['left']['threshold']=True;yield 'bad age',q,u,None
 q=base();q['left']['clock']='2026-04-02';yield 'future',q,u,None
 q=base();q['right']['guard']['unless'][0]['all']={};yield 'bad guard',q,u,None
 q=base();q['facts']['unknown']=True;yield 'field',q,u,None

def fuzz(n):
 for i in range(n):
  q=base();q['birthMD']=rand.choice([[4,1],[3,1],[1,31],[12,31],[2,28],[2,29],[1,1]])
  for s in ('left','right'):
   year=rand.choice((1800,1900,2000,2100,2025,2026,2099,2300,2399));z=q[s]
   z['clock']=str(date(year,*rand.choice([[2,28],[3,1],[4,1],[5,31],[12,31]])))
   z['event']['testday']='2399-12-31';z['range']=['2399-01-01','2399-12-31'];z['years']=sorted([rand.randrange(1600,1900),rand.randrange(1899,2400)]);z['feb29']=rand.choice(['feb','mar']);z['threshold']=rand.randint(1,120)
  if i%7==0:q['facts']['exempt']=True
  if i%13==0:q['right']['event']['actor']='other'
  yield q

def values():return list((name,q,s,w) for name,q,s,w in cases())+[(str(i),q,None,None) for i,q in enumerate(fuzz(1500))]
if __name__=='__main__':
 v=values();txt=json.dumps(v,sort_keys=True);h=hashlib.sha256(txt.encode()).hexdigest()
 if '--freeze' in sys.argv:
  with open(S/'unit.json','x') as f:f.write(txt)
  print(len(v),h);quit()
 assert (S/'unit.json').read_text()==txt
 start=time.process_time();results=[]
 for i,(name,q,s,w) in enumerate(v):
  a=solve(q)
  if s:assert (a['status'],a.get('first'))==(s,w),(i,name,a)
  else:assert a['status']!='unknown',(i,name,q,a)
  results.append([name,a])
 n=sum(s!=None for _,_,s,_ in v);t=time.process_time()-start
 print(len(results),n,h)
 print(collections.Counter(x['status'] for _,x in results[:n]));print(collections.Counter(x['status'] for _,x in results[n:]))
 print('cpu',t,'rss',resource.getrusage(0).ru_maxrss)
 with open(S/'unit.out','x') as f:json.dump(results[:n],f)
 with open(S/'fuzz.sha','x') as f:print(hashlib.sha256(json.dumps(results[n:]).encode()).hexdigest(),file=f)
