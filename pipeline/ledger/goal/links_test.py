"""Fixtures only: no law. Delta results must equal independent cold answers on every edition."""
from links import update,build,digest,validate
from copy import deepcopy
import random

def node(uid,labels=(),refs=(),keys=(),date=2001):
 return dict(unit=uid,keys=sorted(keys or [uid]),date=date,labels=list(labels),refs=[list(r) for r in refs])

def event(i,L,epoch='d1',complete=True):return dict(fixture=True,rev=i,previous=i-1,epoch=epoch,complete=complete,units=L)
def fail(fn):
 try:fn()
 except ValueError:return
 raise AssertionError('accepted invalid input')

def cold(e):
 out={}
 for x in e['units']:
  results=[]
  for key,date,wanted in x['refs']:
   targets=[y for y in e['units'] if key in y['keys']]
   if not targets:v='unresolved'
   elif len(targets)>1:v='ambiguous'
   elif targets[0]['date']!=date:v='date'
   elif not all(l in targets[0]['labels'] for l in wanted):v='labels'
   else:v='ok'
   results.append(v)
  out[x['unit']]=results
 return out

A=node('a',refs=[('b',2001,['1','2']),('z',2004,['4'])]);B=node('b',['1','2'],[('c',2001,['3'])]);C=node('c',['3']);D=node('d');Z=node('z',['4'],date=2004);X=node('x',keys=['z']);W=node('w',['3'],[('a',2001,['7'])],keys=['c'])
E=event(1,[A,B,C,D]);S=build(E);assert S['answers']==cold(E)=={'a':['ok','unresolved'],'b':['ok'],'c':[],'d':[]}
checked=0
def step(new,want=None,withdrawals=()):
 global E,S,checked
 nxt=update(E,S,digest(S),new,withdrawals)
 assert nxt['answers']==cold(new),new
 if want is not None:assert nxt['rechecked']==sorted(want),nxt
 checked+=1;E,S=new,nxt
step(event(2,[A,B,C,D,Z]),'az');step(event(3,[A,B,C,D,Z,X]),'ax');step(event(4,[A,B,C,D,Z]),'a',['x'])
step(event(5,[A,B,D,Z,W]),'abw',['c']);assert S['answers']['b']==['ok']
step(event(6,[A,dict(B,labels=['1']),D,Z,W]),'abw');assert S['answers']['a']==['labels','ok']
step(event(7,[A,B,D,Z,W],epoch='d2'),'abdwz');step(event(8,[A,B,D,Z,W],epoch='d2',complete=False),'abdwz')
step(event(9,[A,B,D,Z,W],epoch='d2'),'abdwz');step(event(10,[A,B,D,Z,W],epoch='d2'),'')
for n in (event(11,[A,B,D,Z]),event(12,[A,B,D,Z,W]),event(11,[A,B,D,Z,W,W]),event(11,[A,dict(B,labels=['1','1']),D,Z,W]),dict(event(11,[A,B,D,Z,W]),fixture=False)):
 fail(lambda:update(E,S,digest(S),n,[]))
N=event(11,[A,B,D,Z,W]);bad=deepcopy(S);bad['answers']['a']=['ok','ok'];bad['answers']['b']=['date'];fail(lambda:update(E,bad,digest(S),N,[]));fail(lambda:update(dict(E,epoch='d3'),S,digest(S),N,[]));fail(lambda:update(E,S,digest(S),N,['a']))
r=random.Random(10000019);ids='abcdefghijk'
for i in range(11,211):
 L=deepcopy(E['units']);u=r.choice(ids);L=[y for y in L if y['unit']!=u];withdrawals=[]
 if u in S['answers'] and len(L) and r.random()<.24:withdrawals.append(u)
 else:
  refs=[(r.choice(ids),r.choice([2001,2002]),['3']) for _ in range(r.randint(0,3))]
  L.append(node(u,['3'] if r.random()<.6 else ['1'],refs,[r.choice(ids)] if r.random()<.23 else [],r.choice([2001,2002])))
 step(event(i,L),withdrawals=withdrawals)
print('cold-equality transitions',checked,'invalid blocked',8,'deterministic dirty sets',9,'seed',10000019)
