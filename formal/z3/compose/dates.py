"""Projection of two election pathways from Public Law 12-52 (FSM).
One same election, FSM date, days relative to receipt. This models a question,
not an assertion that anticipatory compliance is legally unavailable.
"""
from compose import *
# Exact whole record and signature-trimmed review copy, including dates/IDs.
records={'31f6256140ad5645a6201a81a4ab486cd11d4bfb210f591264893e4b5a9d53dd',
         '4b67dfcb991e4f39c9313744ede551c0a303352b7dfee51bc1a4e8c694a6da69'}
slots={1:[50,20,50,20],6:[60],9:[60],10:[45],19:[60,30]}
pattern=re.compile(r'\b([1-9][0-9]{0,2})(?=\s+days)')
def collect(p,xs,ps):
 if p.meta.get('act_id')!='public-laws/congress-12/public-law-12-052' or len(ps)!=25:return
 body=list(ps);mm={}
 for j,nn in slots.items():
  v=ps[j];s=v['text'];mm[j]=list(pattern.finditer(s))
  if len(mm[j])!=len(nn):return
  for m,n in reversed(list(zip(mm[j],nn))):
   if j==1 and n==20 and int(m[1])!=n:return
   s=s[:m.start()]+str(n)+s[m.end():]
  body[j]=dict(v,text=s)
 if digest(json.dumps({**p.meta,'pp':body},sort_keys=True,ensure_ascii=False))not in records:return
 frame='special:105';when='special election in FSM';director='National Election Director';fsm='FSM';subject='same special election'
 def day(k,u='relative day'):return Var(subject,k,u,when,frame)
 w=day('receipt weekday Mon=1','weekday');nom=day('day initially due');due=day('actual election day')
 i=1;x=xs[i];adj=x.t.index('(4) Date of special');src=p.span(x.c,adj)
 def atom(v,op,n,s=src):return p.atom(s,'date',v,op,n)
 def plus(v,n=0):return Linear(((1,v),),n)
 # Date of receipt is day 0. Exactly seven weekdays. Map into the three
 # disjoint classes of the nominal date by modular reduction in Python.
 routes=[]
 for role,m,start in [('presidency',mm[1][0],'(1) After election'),('death before swearing',mm[1][2],'(3) Other vacancies')]:
  j=x.t.index(start);end=x.t.index('notification.',m.end())+len('notification.')
  active=p.atom(p.span(x.c,j,x.t.index('(b) Upon notification',j)),'status',Var(subject,role+'; notification received','bool',when,frame))
  fix=atom(nom,'=',int(m[1]),p.span(x.c,x.t.index('(b) Upon notification',j),end))
  r=x.add(j,end,director,'schedule election','must',active,effect=fix,frame=frame,when=when,place=fsm)
  delay={d:{6:3,0:2}.get((d+int(m[1]))%7,0) for d in range(1,8)}
  cal=OR(*(AND(OR(*(atom(w,'=',d)for d in delay if delay[d]==k)),atom(due,'=',plus(nom,k))) for k in (0,2,3)))
  shifted=x.add(adj,len(x.t),director,'apply weekend proviso','must',active,effect=cal,frame=frame,when=when,place=fsm)
  routes.append((role,r,shifted))
 specs=[(6,0,'303.6','(6) not less','his State;', 'national commissioner','prepare precinct list'),
        (9,0,'305.6',"(6) Each State's",'election.', 'General State Register','publish and make available'),
        (10,0,'306.5','(5) The National','election.', 'National Election Register','publish and make available'),
        (19,0,'707.1','(1) Not less','outside the FSM.',director,'designate special polling places'),
        (19,1,'707.3','(3) Any citizen','prior to the election.', 'intending voter at special place','ensure written notice received')]
 preparation=[]
 for j,z,k,start,stop,sub,action in specs:
  x=xs[j];m=mm[j][z];i=x.t.index(start);end=x.t.index(stop,m.end())+len(stop);s=p.span(x.c,i,end)
  t=day(sub+' — '+action);pred=atom(t,'<=',plus(due,-int(m[1])),s)
  app=p.atom(s,'status',Var(subject,'§'+k+' applies to this election and bearer','bool',when,frame))
  r=x.add(i,end,sub,action,'must',app,effect=pred,frame=frame,when=when,place=fsm)
  # The lower bound is NOT in the text. Attribute it to the scenario,
  # anchored on receipt, and require reopening if it is removed.
  u=p.atom(p.span(xs[1].c),'hypothesis: no qualifying prior act',t,'>=',0)
  r.open.append(p.unknown(s,'applicability to this event, anticipation and computation of days'))
  preparation.append((k,r,u))
 p.special=(routes,preparation)

def asks(p):
 if not hasattr(p,'special'):return
 routes,preparation=p.special
 for trigger,r,a in routes:
  for ref,d,u in preparation:
   rs=[r,a,d];parts=[(r.source.label()+' §105 '+trigger,AND(r.guard,r.effect)),
    (a.source.label()+' weekend',a.effect),
    (d.source.label()+' §'+ref,AND(d.guard,d.effect)),
    ('SCENARIO ONLY: first possible performance at receipt or later (§105)',u)]
   # Removing the timetable/lower bound/deadline must open the case. Keep the
   # same bearer and triggering event for each control. No claim that
   # deleting just the Tuesday adjustment would also resolve the issue.
   live=AND(r.guard,d.guard)
   controls=[('without §105 timing',AND(live,d.effect,u)),('without §'+ref+' lead',AND(live,r.effect,a.effect,u)),('anticipation allowed',AND(live,r.effect,a.effect,d.effect))]
   # NOT of the whole test can simply turn off applicability. Also test
   # a violation by this bearer with all preconditions still live.
   controls.append(('live: breach of §'+ref+' lead',AND(live,r.effect,a.effect,u,NOT(d.effect))))
   yield Ask('special:'+trigger+':'+ref,parts,'unsat',controls,[v.id for v in rs],[i for v in rs for i in v.open])
