"""Polish DU 2017/1999: interaction of aggregation with transitional tiers.
Exact reading template on the held amending act only, not consolidated law.
Domain: symmetric pair, one permit, two identical integral MW ratings,
same day of first use, no other aggregation, common chimney and under 50 MW
combined (no deeming needed). No presumption of exhaustive date classes.
"""
from compose import *
record='7d5830104904b18247f3cf06a8191a52250f1ed554a864e8f489e3de36afcfad'
# Counterfactual slot: align the permit condition in art.1 pt.14 to art.8.
late='na ich budowę wydano po dniu 18 grudnia 2017'
early='na ich budowę wydano przed dniem 19 grudnia 2017'

def collect(p,xs,ps):
 if p.meta.get('act_id')!='ustawa/2017/1999' or len(ps)!=13:return
 s=ps[0]['text'];body=[dict(ps[0],text=s.replace(early,late)),*ps[1:]]
 if digest(json.dumps({**p.meta,'pp':body},sort_keys=True,ensure_ascii=False))!=record:return
 frame='medium:PL';sub='each of a matched pair';when='same installation; transition years'
 def var(name,unit='bool'):return Var(sub,name,unit,when,frame)
 permit=var('building permit','ordinal-day');start=var('put into service','ordinal-day')
 mw=var('each','MW');total=var('effective per source','MW')
 def make(x,i,j,act,guard,effect=True,mode='condition'):
  return x.add(i,j,sub,act,mode,guard,effect=effect,frame=frame,when=when,place='PL')
 def num(src,v,o,n):return p.atom(src,'number',v,o,n)
 def status(src,k):return p.atom(src,'status',var(k))
 def sel(x,i,j):
  ms=list(re.finditer(r'(przed dniem|po dniu|nie później niż w dniu) (\d+) grudnia (\d+) r\.',x.t[i:j]));assert len(ms)==3
  def cmp(v,m):return p.atom(p.span(x.c,i+m.start(),i+m.end()),'date',v,{'przed dniem':'<','po dniu':'>','nie później niż w dniu':'<='}[m[1]],datetime.date(int(m[3]),12,int(m[2])).toordinal())
  ordinary,test,special=map(cmp,[start,permit,start],ms)
  return OR(AND(test,special),AND(NOT(test),ordinary)),OR(ordinary,AND(test,special))
 x=xs[0];i=s.index('3) dwa lub więcej');j=s.index('łączenia).',i)+len('łączenia).');src=p.span(x.c,i,j)
 new,alt=sel(x,i,j);field=AND(status(src,'pair; same permit and day; pts 1 and 2 excluded; common chimney'),num(src,mw,'>=',1),num(src,mw,'<',50))
 ag=make(x,i,j,'combine into one',AND(field,new),num(src,total,'=',Linear(((2,mw),),0)))
 # Explicit hypotheses. Not premises of law. Limit scenario to a
 # realistic date rectangle; leave the solver to find the exact days.
 def case(v,o,d):return p.atom(src,'scenario: date window',v,o,datetime.date(*d).toordinal())
 scenario=AND(case(permit,'>=',(2017,12,1)),case(permit,'<=',(2018,1,1)),case(start,'>=',(2018,12,1)),case(start,'<=',(2019,1,1)),
              p.atom(src,'scenario: no deeming',mw,'<',25))
 separate=p.atom(src,'scenario: no other aggregation',total,'=',mw)
 # One aligned transition at a time; do not require e.g. both an
 # administrative decision and a new regional air programme.
 routes=[]
 for no,host,stop,key,flag in [(8,'9aa. Opracowany','na tym obszarze.','91(9aa)','regional air programme and exceedance; noticeable improvement'),
  (10,'1a. W przypadku instalacji wymagającej','wielkości emisji.','154(1a)','installation requiring notification')]:
  i=s.index(host);j=s.index(stop,i)+len(stop);s1=p.span(x.c,i,j)
  route=make(x,i,j,key+' field',AND(status(s1,flag),num(s1,total,'>=',1),num(s1,total,'<',50)),True,'field')
  y=xs[no-1];i=y.t.index('- 1)');j=y.t.index('- 2)');old,_=sel(y,0,i)
  o=make(y,0,i,'transitional dates '+key,old)
  large=make(y,i,j,'2025 start' if no==8 else 'decision by end 2024',num(p.span(y.c,i,j),total,'>',5))
  small=make(y,j,len(y.t),'2030 start' if no==8 else 'decision by end 2029',num(p.span(y.c,j),total,'<=',5))
  alone=num(p.span(y.c,j),mw,'<=',5)
  routes.append((route,o,large,small,alone))
 p.medium=(ag,field,scenario,new,alt,separate,routes)

def asks(p):
 if not hasattr(p,'medium'):return
 ag,field,scenario,new,alt,separate,routes=p.medium
 for route,o,large,small,alone in routes:
  src=lambda r:r.source.label()+' '+r.action
  rs=[ag,route,o,large,small]
  setup=[('SCENARIO ONLY: aligned rating and dates, calendar window, sum < 50',scenario),
         (src(ag)+' prerequisites',field),(src(route),route.guard)]
  live=AND(*(e for _,e in setup))
  ctrl=[('old dates alone',AND(live,o.guard,NOT(new),separate,small.guard)),
        ('aggregation dates alone',AND(live,NOT(o.guard),new,ag.effect,large.guard,alone))]
  for gap in [True,False]:
   test=setup+([(src(o),NOT(o.guard)),(src(ag)+' dates',NOT(new)),
          ('SCENARIO ONLY: separate under other rules',separate),(src(small)+' rating',small.guard)] if gap else
          [(src(o),o.guard),(src(ag)+' dates and sum',AND(new,ag.effect)),(src(large)+' combined tier',large.guard),(src(small)+' individual rating',alone)])
   yield Ask('medium:'+('neither:' if gap else 'tier-switch:')+route.action,test,'sat',ctrl,
             [r.id for r in rs if r!=large or not gap],[j for r in rs for j in r.open])
