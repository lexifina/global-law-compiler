"""Fixture-only one-shot controller. Single local SQLite file and trusted UTC time.
Trust boundary: approval/event pin, audit checkpoint and runner declarations from caller.
No feeds, law access, launch command, network or schedule.
"""
import json,sqlite3
from links import digest,validate,update,build,req,ident,uniq
from contextlib import contextmanager

def encode(o):return json.dumps(o,sort_keys=True,allow_nan=False,separators=(',',':'))
def identical(a,b):return encode(a)==encode(b)
@contextmanager
def transaction(file):
 c=sqlite3.connect(file,timeout=1,isolation_level=None)
 try:
  c.execute('pragma synchronous=FULL');c.execute('begin immediate')
  c.execute('create table if not exists q(i integer primary key,s text not null,p text not null,t integer not null,n integer not null,d text,h text,finished integer)')
  c.execute('create table if not exists clock(t integer not null)');yield c;c.commit()
 finally:c.close()

def tick(c,t):
 req(type(t)==int and t>=0);prior=c.execute('select t from clock').fetchone()
 if prior:req(t>=prior[0]);c.execute('update clock set t=?',(t,))
 else:c.execute('insert into clock values(?)',(t,))

def check(e):
 req(set(e)=={'event','approved','received','withdrawn','runners','previous_pin'})
 v=e['event'];validate(v);req(e['approved'] is True and uniq(e['withdrawn']))
 req(type(e['received'])==int and e['received']>=0 and uniq(e['runners']) and e['runners']==sorted(e['runners']) and 'links' in e['runners'])
 req(set(v)=={'fixture','rev','previous','epoch','complete','units'})
 for u in v['units']:req(set(u)=={'unit','keys','date','labels','refs'})
 req(v['rev']>1 or (not e['withdrawn'] and e['previous_pin']==''))
 return v['rev']

def admit(f,e,pin,t):
 i=check(e);s=encode(e);req(pin==digest(e) and t>=e['received'])
 with transaction(f) as c:
  tick(c,t);seen=c.execute('select s,p from q where i=?',(i,)).fetchone()
  if seen:req(seen==(s,pin));return 'replay'
  if i>1:
   old=c.execute('select s,p,t from q where i=?',(i-1,)).fetchone();req(old and e['previous_pin']==old[1] and old[2]<=e['received'])
   prior=json.loads(old[0]);req(digest(prior)==old[1]);req(set(validate(prior['event']))-set(validate(e['event']))==set(e['withdrawn']))
   req(prior['runners']==e['runners'] or prior['event']['epoch']!=e['event']['epoch'])
  c.execute('insert into q(i,s,p,t,n) values(?,?,?,?,0)',(i,s,pin,e['received']));return 'pending'

def info(f,t):
 with transaction(f) as c:
  tick(c,t);q=c.execute('select i,t,n,h,finished from q order by i').fetchall()
  return dict(backlog=[(i,n,t-r) for i,r,n,h,d in q if not h],missed=[i for i,r,n,h,d in q if (t if d is None else d)-r>86400],last=next(((i,h) for i,r,n,h,d in reversed(q) if h),(0,'')))

def run(f,start,finish,previous,runner,active):
 # In-memory quick mocks only! No real tasks under this database lock.
 with transaction(f) as c:
  tick(c,start);head=c.execute('select i,h from q where h is not null order by i desc limit 1').fetchone() or (0,'');req(head==previous)
  row=c.execute('select i,s,p,t from q where h is null order by i limit 1').fetchone()
  if row is None:return 'empty'
  i,s,p,r=row;e=json.loads(s);req(digest(e)==p and check(e)==i==head[0]+1 and r==e['received']);v=e['event']
  if i==1:linked=build(v)
  else:
   os,op,od=c.execute('select s,p,d from q where i=?',(i-1,)).fetchone()
   old,d=json.loads(os),json.loads(od);req(digest(old)==op==e['previous_pin'] and digest(d)==head[1] and d['event_pin']==op)
   linked=update(old['event'],d['links'],d['pin'],v,e['withdrawn'])
  c.execute('update q set n=n+1 where i=?',(i,));units=sorted(validate(v));receipts={}
  try:
   req(e['runners']==active)
   for name in active:
    if name=='links':continue
    expected=dict(name=name,event_pin=p,units=units,epoch=v['epoch'],ok=True)
    answer=runner(name,json.loads(s));req(identical(answer,expected));receipts[name]=answer
  except (ValueError,TimeoutError):
   tick(c,finish);return 'unfinished'
  tick(c,finish);doc=dict(event_pin=p,prev=head[1],links=linked,pin=digest(linked),runners=receipts,finished=finish)
  h=digest(doc);c.execute('update q set d=?,h=?,finished=? where i=?',(encode(doc),h,finish,i));return i,h,doc
