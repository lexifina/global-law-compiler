"""Fixed-reading cohort sensitivity. A continuing non-special established post,
no early or extended retirement, 1 April birthday, April or October appointment.
Half-year grid counts anniversaries exactly on this domain. Distinguish reading
§12's *specified age* from following §22's *dated retirement event*.
"""
from compose import *
record='39da7ded60918af067574fa7b5b171ad8ad8934bdae48686851d358d3a288c60'
# Counterfactual only: replacing every §12(3A) eight-year screen with six.
original='is not less than eight years';twin='is not less than six years'

def collect(p,xs,ps):
 if p.meta.get('act_id')!='acts/1981/70-public-service-superannuation' or len(ps)!=76:return
 text=ps[16]['text'];i=text.find('(3A) Any other person');old=text[:i]+text[i:].replace(twin,original)
 if text not in (old,old[:i]+old[i:].replace(original,twin)):return
 body=[*ps[:16],dict(ps[16],text=old),*ps[17:]]
 if digest(json.dumps({**p.meta,'pp':body},sort_keys=True,ensure_ascii=False))!=record:return
 x,y,z=xs[16],xs[27],xs[23];frame='service:BM';sub='ordinary public officer';when='first appointment; projected continuous service'
 def v(name):return Var(sub,name,'half-years from 1 Apr 1900',when,frame)
 def flag(name):return Var(sub,name,'bool',when,frame)
 hire,birth,exit=map(v,('hired','born','ordinary retirement'))
 def src(x,i,j):return p.span(x.c,i,j)
 def make(x,i,j,act,guard,effect=True,mode='condition',unless=False):
  return x.add(i,j,sub,act,mode,guard,effect=effect,frame=frame,when=when,place='BM',unless=unless)
 def born(s):
  # Fix the quarter day and bound cohorts. An auxiliary integer year is
  # redundant for the age-difference test, necessary for the date windows.
  return p.atom(s,'scenario: April birth',birth,'=',Linear(((2,Var(sub,'birth year index','years after 1900',when,frame)),)))
 def tick(y):return 2*(y-1900)
 i=x.t.index('(3A) Any other person');field=src(x,i,x.t.index('(a)',i));j=x.t.index('(4) An election under',i)
 s4=src(x,j,x.t.index('[Section 12',j));elect=p.atom(s4,'status',flag('deliver election in form and within 60 days'))
 case=AND(p.atom(field,'scenario',flag('ordinary established first entrant; continuous contributions if admitted; no other bars or special retirement')),
    born(field),p.atom(field,'scenario',hire,'>=',tick(2027)),p.atom(field,'scenario',hire,'<=',tick(2039)),
    p.atom(field,'scenario',hire,'<',Linear(((1,birth),),128)))
 e=make(x,j,x.t.index('[Section 12',j),'file',True,elect,'must')
 j=y.t.index('(2) Any other contributor');k=z.t.index('19 (1)');l=z.t.index('(a)',k)
 age=z.t.index('(d) in the case of any other contributor',l);end=z.t.index(';',age)
 oldEnough=make(z,age,end,'retire after sixty',p.atom(src(z,age,end),'age',exit,'>=',Linear(((1,birth),),120)))
 service=p.atom(src(z,k,l),'continuous contributions',exit,'>=',Linear(((1,hire),),16))
 right=make(z,k,l,'receive pension if uninterrupted from entry',service)
 def threshold(s,q,a):return p.atom(s,'hire at age',hire,q,Linear(((1,birth),),2*a))
 def window(s,n,t):return p.atom(s,'effective window',t,'<' if n==0 else '>=',tick(2033 if n<2 else 2035))
 count=8 if text==old else 6;entrance=[];ages=[];departure=[];dates=[]
 for n in range(3):
  a=x.t.index('('+'abc'[n]+')',i);b=x.t.index('years;',x.t.index('(ii)',a))+6 if n<2 else x.t.index('years.',x.t.index('(ii)',a))+6
  s=src(x,a,b);ban=AND(threshold(s,'>=',60+n),window(s,n,hire));h=x.t.index('(ii)',a)
  # §12(3A) cites an age in §22(2), not scheduled retirement itself.
  mark=v('age date from §22(2)('+ 'abc'[n]+')')
  span=p.atom(src(x,h,b),'minimum interval',mark,'>=',Linear(((1,hire),),2*count))
  entry=make(x,a,b,'contribute or receive benefit',ban,mode='must-not',unless=AND(elect,span))
  entrance.append(entry)
  a=y.t.index('('+'abc'[n]+')',j);b=y.t.index('age;',a)+4 if n<2 else y.t.index('age:',a)+4
  s=src(y,a,b);years=68+n
  event=make(y,a,b,'turn '+str(years),p.atom(s,'age',mark,'=',Linear(((1,birth),),2*years)))
  dates.append(mark)
  ages.append(event);departure.append(make(y,a,b,'retire',window(s,n,mark),p.atom(s,'date',exit,'=',mark),'must'))
 latest=[NOT(departure[0].guard),window(s,2,dates[1])]
 p.service=(e,case,oldEnough,right,entrance,ages,departure,latest)

def asks(p):
 if not hasattr(p,'service'):return
 e,case,oldEnough,right,bans,ages,dep,latest=p.service
 # Require the event also satisfies *first* applicable birthday, not
 # merely newest tier. For §12 select newest; an older cumulative ban would not rescue a blocked entrant.
 def label(r):return r.source.label()+' '+r.action
 for j in (0,1):
  i=2;b=bans[j];h=dep[i]
  # First or second hire tier, final retirement tier. Older hire bars may also
  # bind j=1. Identify sensitivity at *j*, not a conclusion of permission.
  setup=[('SCENARIO ONLY: ordinary established cohort, Apr/Oct grid, full career',case),
         (label(e),e.effect),(label(b)+' trigger',b.guard),
         (label(bans[j+1])+' hire before next date',NOT(bans[j+1].guard[2])),
         *[(label(ages[n]),ages[n].guard)for n in range(i+1)],
         *[(label(dep[n])+(" vs "+label(dep[2]) if n else "")+' outside tier on birthday (supersession)',latest[n])for n in range(i)],
         (label(h),AND(h.guard,h.effect)),(label(oldEnough),oldEnough.guard)]
  common=AND(*(t for _,t in setup))
  test=setup+[(label(right)+' duration only',right.guard),(label(b)+' interval fails after election',NOT(b.unless[2]))]
  ctrl=[('sufficient on both clocks',AND(common,b.unless,right.guard)),
        ('short on both clocks',AND(common,NOT(b.unless),NOT(right.guard)))]
  rs=[e,b,bans[j+1],*ages[:i+1],*dep[:i+1],oldEnough,right]
  yield Ask('service:shift-'+'ab'[j],test,'sat',ctrl,[r.id for r in rs],list(dict.fromkeys(k for r in rs for k in r.open)))
