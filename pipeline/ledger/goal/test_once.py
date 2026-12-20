"""Durability mock: transactions reopen DB every operation. stdlib only."""
from once import admit,info,run,transaction,digest
from tempfile import TemporaryDirectory
import os,sys,json,sqlite3,subprocess
from copy import deepcopy

def mock(name,e):return dict(name=name,event_pin=digest(e),units=sorted(x['unit'] for x in e['event']['units']),epoch=e['event']['epoch'],ok=True)

def fault(kind):
 def send(name,e):
  if name=='detect':return mock(name,e)
  if kind=='abort':os._exit(37)
  if kind=='timeout':raise TimeoutError
  d=mock(name,e)
  if kind=='drop':d['units'].pop()
  elif kind=='stale':d['event_pin']='0'*64
  elif kind=='switch':d['name']='detect'
  elif kind=='epoch':d['epoch']='a'
  elif kind=='truthy':d['ok']=1
  elif kind=='leak':d['other']=0
  elif kind=='false':d['ok']=False
  else:raise AssertionError(kind)
  return d
 return send

active=['detect','joint','links'];head=(0,'')
if len(sys.argv)==2 and sys.argv[1]=='crash':
 # Inherit private temp directory path from environment; no writes elsewhere.
 run(os.environ['FIXTURE_DB'],11,20,head,fault('abort'),active);raise AssertionError

def block(fn):
 global blocked
 try:fn()
 except ValueError:blocked+=1;return
 raise AssertionError('accepted invalid')

def oracle(e):
 out={}
 for x in e['units']:
  a=[]
  for key,d,labels in x['refs']:
   possible=[y for y in e['units'] if key in y['keys']]
   if not possible:a.append('unresolved')
   elif len(possible)>1:a.append('ambiguous')
   elif possible[0]['date']!=d:a.append('date')
   else:a.append('ok' if all(k in possible[0]['labels'] for k in labels) else 'labels')
  out[x['unit']]=a
 return out

def node(k,d,refs=(),key=None):return dict(unit=k,keys=[key or k],labels=['l'],refs=[[s,1,['l']] for s in refs],date=d)
def next_(old,arrivals,units,delids=[],epoch='b',runners=active):
 i=old['event']['rev']+1 if old else 1
 return dict(approved=True,event=dict(fixture=True,rev=i,previous=i-1,units=units,epoch=epoch,complete=True),withdrawn=delids,previous_pin=digest(old) if old else '',runners=runners,received=arrivals)

blocked=0; extra=['detect','joint','links','third']
with TemporaryDirectory() as tmp:
 f=tmp+'/q.db'; a=node('a',1,['b']);b=node('b',1);c=node('c',1,['a']);u=[a,c];v=[a,c,b]
 def ingest(e,t=10,p=None):return admit(f,e,p or digest(e),t)
 e1=next_(None,0,u);e2=next_(e1,1,v);e3=next_(e2,5,u+ [node('b',2)]);e4=next_(e3,7,u,['b']);e5=next_(e4,9,u,epoch='c',runners=extra)
 block(lambda:ingest(e2));block(lambda:ingest(e1,p='bad'));block(lambda:ingest(dict(e1,approved=False)));block(lambda:ingest(dict(e1,received=11)))
 assert ingest(e1)=='pending' and ingest(e1)=='replay';block(lambda:ingest(dict(e1,received=1)))
 block(lambda:ingest(e3));block(lambda:ingest(dict(e2,previous_pin='')));assert ingest(e2)=='pending' and ingest(e3)=='pending'
 block(lambda:ingest(dict(e4,withdrawn=[])));assert ingest(e4)=='pending';block(lambda:ingest(next_(e4,9,u,runners=extra)));assert ingest(e5)=='pending'
 block(lambda:info(f,8));block(lambda:run(f,11,10,head,mock,active))
 r=subprocess.run([sys.executable,'-B',__file__,'crash'],env=dict(os.environ,FIXTURE_DB=f),timeout=5);assert r.returncode==37
 assert info(f,12)['backlog'][0]==(1,0,12)
 for kind in 'timeout drop stale switch epoch truthy leak false'.split():assert run(f,12,12,head,fault(kind),active)=='unfinished'
 assert info(f,86400)==dict(backlog=[(n,8 if n==1 else 0,86400-r) for n,r in enumerate([0,1,5,7,9],1)],missed=[],last=head)
 for i,e in enumerate([e1,e2,e3,e4,e5],1):
  t=[86400,86402,86403,86408,86409][i-1];runners=active if i<5 else extra
  if i==5:assert run(f,t,t,head,mock,active)=='unfinished'
  if i==2:
   block(lambda:run(f,t,t,(1,'bad'),mock,active));block(lambda:run(f,t,t,(0,''),mock,active));assert info(f,t)['missed']==[2]
  j,h,d=run(f,t,t,head,mock,runners);assert i==j and d['links']['answers']==oracle(e['event']) and digest(d)==h and d['prev']==head[1] and d['event_pin']==digest(e);head=(i,h)
  assert d['links']['rechecked']==sorted(x['unit'] for x in e['event']['units'])
 assert info(f,t)==dict(last=head,backlog=[],missed=[2,4]);assert run(f,t,t,head,mock,extra)=='empty';assert ingest(e5,t)=='replay'
 e6=next_(e5,t,u,epoch='c',runners=extra);assert ingest(e6,t)=='pending'
 with transaction(f) as db:db.execute("update q set d='{}' where i=5")
 block(lambda:run(f,t,t,head,mock,extra));assert info(f,t)['backlog']==[(6,0,0)]
 print(json.dumps(dict(cold_matches=5,missed=[2,4],crash_rollback=1,invalid=blocked,incomplete=9,head=head)))
