"""Counterfactual regression deck. Not law, discovery rates or a general parser.
Whole held texts and marked local edits; no side schedule. Manually annotate
spans, and read polarity / slots from those words, not from expected results.
"""
from run import *
from copy import deepcopy
from pathlib import Path
from prose import Prose

class Text:
 def __init__(self,a,sub,action,event):
  self.a=a;self.p=extract(a);self.frame='fixture';self.sub=sub;self.what=action;self.event=event
  self.xs=[Prose(self.p,o['prov_id'],{})for o in a['pp']]
  self.ids=[x.c for x in self.xs]
 def v(self,name,u='bool'):return Var(self.sub,name,u,self.event,self.frame)
 def span(self,n,words):
  t=self.xs[n].t;assert t.count(words)==1,words
  start=t.index(words);return self.p.span(self.ids[n],start,start+len(words))
 def var(self,n,words,key,kind='status',val=True):return self.p.atom(self.span(n,words),kind,self.v(key),'=',val)
 def rule(self,n,words,mode,e,**kw):
  src=self.span(n,words) if words else self.p.span(self.ids[n]);p=self.p
  return p.add(Rule('T'+str(len(p.rules)),src,self.sub,self.what,mode,e,when=self.event,frame=self.frame,open=[p.unknown(src,'limited counterfactual interpretation')],**kw))
 def link(self,r,k,to,n,text):r.links.append((k,to.id,self.span(n,text)))

def load(k):return json.loads(Path('pilot',k).read_text())
def edit(a,n,before,after):
 a=deepcopy(a);t=a['pp'][n];assert t['text'].count(before)==1,before
 t['text']=t['text'].replace(before,after);return a

def hare(a):
 # One seller, one hare, actual or proposed sale, same place/day. Not the penalty rule.
 d=Text(a,'seller','sell this hare','sale day')
 gb='in Great Britain';animal='hare';loc=d.var(1,'in any part of Great Britain',gb);category=d.var(1,'any hare or leveret,',animal,'category')
 when=d.var(1,'during the months of March, April, May, June, or July','March to July inclusive','date')
 ban=d.rule(1,d.xs[1].t.split(', and any person')[0],'must-not',AND(when,loc,category))
 t=d.xs[2].t;rest='there sold or exposed for sale';part=t.split('apply to ')[1].split(',')[0].split(' sold')[0]
 region=d.var(2,rest if 'Great Britain' in part else 'sold or exposed for sale in Great Britain',gb)
 what=d.var(2,'hares',animal,'category');test=AND(region,what)
 if part!='hares':
  assert part=='foreign hares imported into Great Britain'
  test=AND(test,d.var(2,'foreign','foreign','category'),d.var(2,'imported into Great Britain','imported'))
 e=d.rule(2,None,'exception',test);d.link(ban,'except',e,2,'This Act shall not apply')
 return d.p

def register(a):
 # Read at expiry, expressly assuming remaining formalities met, scoped by art.1 + art.3.
 # Proof of naturalisation beats mere proof of request. Later decisions are separate events.
 d=Text(a,'jornalista estrangeiro','manter o registo provisório','decorrido o prazo do art. 1º')
 who='titular abrangido';form='demais formalidades legais';app='prova do pedido regular';nat='prova da naturalização'
 cl=d.var(1,'registo provisório de jornalistas estrangeiros',who);day=d.var(1,'por 120 dias, a contar da data da publicação deste decreto-lei','check at expiry','date')
 limited=d.var(3,'preenchidas as demais formalidades legais',form)
 field=d.rule(1,None,'field',AND(cl,day))
 # The requested subdomain (formalities satisfied) is made explicit as an additional guard on the field.
 gate=d.var(3,'até a decisão','no intervening application decision')
 condition=d.rule(3,d.xs[3].t.split('º ')[1].split('.')[0],'condition',AND(limited,gate))
 d.link(field,'requires',condition,3,'demais formalidades legais')
 t=d.xs[2].t;present=d.var(2,'titular do registo provisório',who);n=d.var(2,'prova de sua naturalização',nat)
 if 'ou de a ter requerido' in t:n=OR(n,d.var(2,'ou de a ter requerido na devida forma',app))
 d.rule(2,None,'must-not',AND(present,NOT(n)))
 f=d.var(3,'apresentar a prova de naturalização',nat);proof=d.var(3,'prova de apresentação de requerimento',app)
 # Conversion ends provisional status. Only request still pending; restrict field accordingly.
 d.rule(3,d.xs[3].t.split(', ao que')[0],'must-not',AND(f,limited))
 # Pending here = no intervening decision on such an application (if any).
 # Discharge decision branches are not competing responses on this day.
 test=AND(NOT(f),proof,gate)
 if 'apresentado pessoalmente' in d.xs[3].t:test=AND(test,d.var(3,'apresentado pessoalmente','pedido pessoal'))
 d.rule(3,'ao que'+d.xs[3].t.split(', ao que')[1].split('.')[0],'must',test)
 return d.p

def decks():
 a=load('gb2');yield 'swallowed',hare,a,edit(a,2,'foreign hares imported into Great Britain, and there sold or exposed for sale','hares sold or exposed for sale in Great Britain')
 a=load('br4');yield 'duties',register,a,edit(a,2,' ou de a ter requerido na devida forma','')
 yield 'gap',register,a,edit(a,3,'apresentação de requerimento','apresentação de requerimento apresentado pessoalmente')
 a=json.loads(Path('review5/meeting.json').read_text())
 yield 'cross',extract,a,edit(a,next(i for i,p in enumerate(a['pp'])if 'Five members' in p['text']),'Five members of the Commission constitute','Eight members of the Commission constitute')
 a=json.loads(Path('review5/ie.json').read_text())
 yield 'voyage:definition',extract,a,edit(a,5,'eighteen years;','sixteen years;')
 a=load('gb5');b='said recited Act.'
 def append(kw):return edit(a,1,b,b+' '+kw)
 for k,c in local.items():
  yield k,jury,*[append(c.replace('@@',tail))for tail in [dead,either]]

dead='the person has died';unfit='the person has ceased to be qualified to serve as a juror';either=dead+' or '+unfit
local={
 'forbidden':'In making such returns, the sheriff shall not pass over a listed name if @@.',
 'impossible':'For the permission under section 4 the additional condition is that it is not the case that @@.',
 'shadow':'Notwithstanding section 4, in making such returns if @@ the sheriff shall pass over that listed name, entering the date and reason at the time.'}

def jury(a):
 d=Text(a,'sheriff','pass over listed name','this return')
 # scope restricted to listed person, return under recited Act. Death and loss of qualification
 # are distinct events (not assumed disjoint); proper notation required as part of permission.
 date=d.var(0,'provided the date','date entered');reason=d.var(0,'reason thereof','reason entered')
 time=d.var(0,'at the time','contemporaneous notation')
 A=d.var(0,'shall die','death');B=d.var(0,'cease to be qualified to serve as a juror','disqualification')
 r=d.rule(0,None,'may',AND(OR(A,B),date,reason,time))
 t=d.xs[1].t.split('said recited Act. ')[1]
 c=d.var(1,dead,'death');e=OR(c,d.var(1,unfit,'disqualification')) if unfit in t else c
 if 'shall not' in t:d.rule(1,t,'must-not',e)
 elif 'additional condition' in t:
  h=d.rule(1,t,'condition',NOT(e));d.link(r,'requires',h,1,'For the permission under section 4')
 else:
  assert 'Notwithstanding section 4' in t
  # Superseding mandatory route; only priority is being tested, not compliance.
  effect=AND(d.var(1,'entering the date','date entered'),d.var(1,'reason','reason entered'),d.var(1,'at the time','contemporaneous notation'))
  h=d.rule(1,t,'must',e,effect=effect);d.link(r,'subject-to',h,1,'Notwithstanding section 4')
 return d.p

def check():
 cases=0
 for k,project,clean,bad in decks():
  dif=[p['prov_id']for p,r in zip(clean['pp'],bad['pp']) if p!=r];assert len(dif)==1
  for label,a in enumerate((clean,bad)):
   p=project(a);s=Engine(p);assert s.background['result']=='sat'
   qs=[q for q in limited(p)if q.kind==k];assert len(qs)==1,(k,len(qs));q=qs[0]
   row=s.answer(q);assert row['verdict']=='UNKNOWN' and not row['hit']
   assert row['signal']==label,(k,row)
   bg=[p.bg[j][1]for j in row['background_indices']]
   for name,f in [('positive',q.f),('negative',NOT(q.f))]:
    assert row[name]['result']==cvc_check(p,bg+[f])
   assert row['negative']['result']=='sat'
   assert all(row['live'+str(i)]['result']=='sat' for i in range(len(q.controls)))
   clauses={p.rules[id].source.clause for id in q.rules};assert len(clauses)>=2 and dif[0] in clauses
   for item in [*p.rules.values(),*p.atoms.values()]:
    x=item.source;assert x.words.encode()==p.text[x.clause].encode()[x.start:x.end]
   print(k,'edited' if label else 'control',row['positive']['result'],row['variables'],len(clauses),'clauses')
   cases+=1
 assert cases==16
if __name__=='__main__':check()
