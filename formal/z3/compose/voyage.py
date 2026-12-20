"""Hand-reviewed source overlay, not a discovery extractor. Ireland 1933 No 29.
Full record hash or ONLY controlled changes of the 3 numeric slots below.
No present-law, adequacy, scheduling or entitlement conclusion.
"""
from agecase import *
source='46b09a2482842d41eb4f27bdef907ac4745bc8a5f1816ccc0f838d973466fcb2'
metadata='da421c69a855089d069529b5245508a353f02ff42b2593de399ae9ec8cf98b69'
def collect(p,parts,ps):
 if len(parts)!=8 or p.meta.get('act_id')!='acts/1933/29-merchant-shipping-international-labour-conventions-act-1933' or p.meta['lang']!='en':return
 # Preserve leaf ordering, clause identifiers, title, version, URL, dates, jurisdiction.
 lock={**p.meta,'pp':[{k:v for k,v in item.items() if k!='text'} for item in ps]}
 if digest(json.dumps(lock,sort_keys=True,ensure_ascii=False))!=metadata:return
 _,_,x,y,_,d,_,s=parts
 if len({tuple(p.scopes[a.c][k]for k in ('in_force_from','in_force_to')) for a in (x,y,d,s)})!=1:return
 top=unique(parts,'young person')
 if not top or top[0]!=d:return
 b=top[1];threshold=rx('young persons? over the age of ('+N+') years');mm=list(threshold.finditer(x.t))
 if len(mm)!=2:return
 t=[a.t for a in parts];t[5]=d.t[:b.start('cap')]+'eighteen'+d.t[b.end('cap'):]
 for m in mm[::-1]:t[2]=t[2][:m.start(1)]+'sixteen'+t[2][m.end(1):]
 if digest('\0'.join(t))!=source:return
 event='same port employment';sub='worker';act='be employed as trimmer or stoker';frame='voyage:'+d.c
 def v(name,u='bool'):return Var(sub,name,u,event,frame)
 def find(a,f,end=None):
  i=a.t.index(f);return i,i+len(f) if end is None else a.t.index(end,i)+len(end)
 def src(a,*arg):return p.span(a.c,*find(a,*arg))
 def atom(a,name,*arg,kind='status'):return p.atom(src(a,*arg),kind,v(name))
 def rule(a,begin,end,mode,g,**kw):return a.add(*find(a,begin,end),sub,act,mode,g,frame=frame,when=event,**kw)
 # Finite quotient of an ordered age: 2n for exact integer n, 2n+1 for any strictly between n and n+1.
 age=v('age boundary index','2n exact; 2n+1 interior');term=v('young person')
 compare=p.atom(span(d,b,'cmp'),'boundary quotient',age,'<',2*num(b['cap']))
 defined=d.rule(b,sub,'definition','definition',compare,p.atom(span(d,b,'term'),'term',term),frame=frame,when=event)
 # Ship: 'whose ordinary course' applied to entire list; fishing inclusion independent.
 ship=v('ship');sea=atom(d,'sea-going','sea-going ship or boat');reg=atom(d,'registered locally','registered in Saorstát Eireann')
 fishing=atom(d,'fishing boat on register','fishing boat entered','Saorstát Eireann')
 local=atom(d,'listed harbour craft within limit','any tug','regularly employed');ordinary=atom(d,'in ordinary occupation','if and so long','ordinary occupation')
 sd=rule(d,'the expression “ship”','occupation.','definition',AND(OR(AND(sea,reg),fishing),NOT(AND(local,ordinary))),effect=p.atom(src(d,'“ship”'),'term',ship))
 def young(a,t):return p.atom(src(a,t),'term',term)
 def vessel(a,t):return p.atom(src(a,t),'term',ship)
 # §2(1)(a) removes the prohibition, gives no separate permission.
 school=AND(atom(x,'training or school','school-ship or training-ship'),atom(x,'approved','approved by the Minister','Commerce'),atom(x,'supervised','supervision','said Minister'))
 steam=atom(x,'mostly not steam','mainly propelled','steam')
 schage=p.atom(src(s,'not less than sixteen years of age'),'boundary quotient',age,'>=',32)
 coast=AND(schage,atom(s,'fit on examination','found physically fit after medical examination'),atom(s,'qualifying trade','exclusively engaged','Japan'),atom(s,'qualifying regulations satisfied','subject to regulations','countries.'))
 conven=rule(s,'(c) To','countries.','condition',coast)
 carve=rule(x,'(a) the foregoing','to this Act;','exception',OR(school,steam,coast),links=[('limb (iii) incorporates',conven.id,src(x,'paragraph (c) of Article 3'))])
 # §2(1)(b) a permission plus an associated staffing duty. Both workers assumed on the same occasion;
 # the second worker is not silently identified with this one (pair compliance is a separate question).
 port=atom(x,'in port and vacancy','where in any port','is required for any ship');none=atom(x,'no worker over eighteen available','no person over','place')
 def over(i):return p.atom(span(x,mm[i],0),'boundary quotient',age,'>',2*num(mm[i][1]))
 permits=AND(port,none,vessel(x,'is required for any ship'),young(x,mm[0][0]+' may'),over(0))
 may=rule(x,'(b) where','may be employed as trimmer or stoker','may',permits)
 duty=x.add(*find(x,'but in any such case','eighteen years.'),'employer','employ two in place of one','must',permits,frame=frame,when=event,effect=AND(young(x,'two young persons'),over(1),atom(x,'two in place of one','two young persons','eighteen years.',kind='relation')))
 higher=src(x,'Subject to the provisions of this section');narrow=AND(young(x,'no young person'),vessel(x,'in any ship:'))
 ban=rule(x,'Subject to the provisions','any ship:','must-not',narrow,links=[('except',carve.id,carve.source),('subject-to',may.id,higher)])
 # §3. 'Current' is a status at work, not a fresh 12-month period from delivery.
 delivered=atom(y,'qualifying certificate already delivered for this work','there has been delivered','in that capacity')
 current=atom(y,'within twelve months from grant','period of twelve months','no longer')
 ext=atom(y,'period expired during this voyage and voyage not ended','if the said period','end of the voyage')
 valid=AND(delivered,OR(current,ext));family=atom(y,'only same family employed','only members','are employed')
 official=atom(y,'authorised by statutory officer or recognised person','a superintendent','this section.')
 urgent=atom(y,'urgency authorisation given','on the ground of urgency','master of the ship')
 beyond=atom(y,'beyond first call after embarkation','beyond the first port','thereon')
 urgentCase=AND(official,urgent,NOT(beyond))
 auth=rule(y,'(b) the competent','foregoing provisions of this section.','exception',urgentCase)
 exempt=rule(y,'(a) the foregoing','are employed;','exception',family)
 broad=AND(young(y,'no young person'),vessel(y,'in any ship,'))
 med=rule(y,'Subject to the provisions','that capacity:','must-not',broad,unless=valid,links=[('except',exempt.id,exempt.source),('except',auth.id,auth.source)])
 p.voyage=defined,sd,conven,carve,may,duty,ban,med,exempt,auth

def asks(p):
 if not hasattr(p,'voyage'):return
 df,sd,coast,carve,may,duty,ban,med,family,auth=p.voyage
 def ask(k,rr,items,checks,remove=()):
  rs=[df,sd,*rr];labels=[r.source.label()for r in remove]
  return Ask('voyage:'+k,[(r.source.label()+' '+key,e) for r,key,e in items],'unsat',checks,[r.id for r in rs],list(dict.fromkeys(i for u in rs for i in u.open)),labels)
 perm=(may,'permission',may.guard);demand=(duty,'first of two within staffing rule',duty.effect)
 medical=[(med,'NOT (medical bar)',NOT(AND(med.guard,NOT(med.unless),NOT(family.guard),NOT(auth.guard))))]
 # Live alternative, bar live, joint bar attainable. The negative polarity is over the whole conjunction.
 avail=NOT(medical[0][2]);control=[('permission live',may.guard),('bar live',avail),('blocked instance',AND(may.guard,avail))]
 yield ask('forbidden',[may,med,family,auth],[perm,*medical],control)
 # Staffing condition plus medical bar; check which age guard (if any) is doing the work.
 yield ask('staffing',[may,duty,med,family,auth],[perm,demand,*medical],control+[('first worker in staffing class',duty.effect)])
 # Independent probes on the lower and upper bounds: test before medical/staffing screens.
 yield ask('definition',[may],[perm],[('term alone',df.effect)],(df,))
 yield ask('definition-duty',[duty,may],[demand],[('term alone',df.effect)],(df,))
 # Ask whether the ordinary §2 ban has anything left to do when §3 permits work
 # (not the converse). Deleting the permission or removing §3 must reopen that class.
 narrow=[(ban,'general bar',ban.guard),(carve,'not excluded',NOT(carve.guard))]
 pre=AND(ban.guard,NOT(carve.guard));ok=medical[0][2]
 yield ask('priority',[ban,carve,coast,may,med,family,auth],narrow+[(may,'not displaced by permission',NOT(may.guard)),*medical],
  [('before §2(b)',AND(pre,ok)),('prior route',AND(may.guard,pre,ok)),('without §3',AND(pre,NOT(may.guard)))])
