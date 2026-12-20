"""Single-event age window. Separate a local non-application from a prohibition.
Test ONLY immediate capacity; no survival/vesting or rights under other law.
"""
from prose import rx,N,num,scope
from ir import *
from compose import Ask
terms=r'(?:young person|minor|child|juvenile|infant)'
word=r'["“‘\'](?P<term>'+terms+r')["”’\']'
marker=rx(word+r'\s+(?:means|includes|has the meaning|does not include|shall)\b')
bound=rx(r'(?:^|\b\d+[A-Z]?\.?[— -]*(?:\(1\) )?)In this Act[—: -]+(?:the expression )?'+word+r' means a person (?P<cmp>(?:who (?:is |has )?)?(?:under|below|not attained|not reached) (?:the )?(?:age of )?(?P<cap>'+N+r') years)[;.]')

def unique(parts,term):
 ds=[(x,m)for x in parts for m in marker.finditer(x.t) if norm(m['term'])==term]
 if len(ds)!=1:return
 d,m=ds[0];b=bound.search(d.t)
 if not b or m.start('term')!=b.start('term') or len(d.t[:b.start()].strip())>80:return
 if d.t[:b.start()].strip() not in ('','Definitions.','Interpretation.'):return
 return d,b

def span(x,m,group):return x.p.span(x.c,*m.span(group))
def dfn(d,b,v,a):
 p=d.p;cmp=p.atom(span(d,b,'cmp'),'number',a,'<',num(b['cap']));eff=p.atom(span(d,b,'term'),'term',v)
 return d.rule(b,v.subject,'definition','definition',cmp,eff,frame=v.frame,when=v.when)
def pair(i):
 return r'(?P<g%s>(?P<c%s>male|female) (?P<t%s>%s) under the age of (?P<n%s>%s) years)'%(i,i,i,terms,i,N)
paired=rx(r'\s*\d+[a-z]?\.?[— -]+\(1\) (?P<except>Nothing in this section shall apply in relation to any '+pair(1)+' or to any '+pair(2)+r'\.) +\(2\) (?P<permit>It shall be lawful for a (?P<bearer>'+terms+r') (?P<now>upon) or (?P<plan>in contemplation of) his or her marriage, (?P<court>with the sanction of the [a-z]+ Court), to (?P<act>make a valid and binding settlement or contract for the settlement) of all or any part of (?P<own>his or her property), or (?P<power>property over which he or she has any power of appointment), whether real or personal, or whether in possession, reversion, remainder, or expectancy);')
# Do not generalise this language of powers to other instruments.
rest=rx(r' and any conveyance, appointment or assignment of any such real or personal property or contract to make a conveyance, appointment, or assignment thereof, executed by a (?P<t>'+terms+r'), in the circumstances aforesaid and with the sanction of the (?P<ct>[a-z]+ Court), for the purpose of giving effect to such a settlement shall be as valid and effectual as if the (?P=t) were a person of full age: +Provided that— +\(a\) (?P<restricted>subsection \(2\) shall not extend to powers as to which it is expressly declared that they shall not be exercised by a (?P=t)); and +\(b\) where any appointment under a power of appointment, or any disentailing assurance, has been executed by a (?P=t) tenant in tail under this section and the person executing the appointment or assurance subsequently dies while he or she is still a (?P=t), then the appointment or disentailing assurance shall become absolutely void\.\s*')

def collect(p,parts):
 if p.meta['lang']!='en' or scope.amend.search(p.meta.get('title') or ''):return
 for x in parts:
  if 'in contemplation of' not in x.t.lower():continue
  m=paired.match(x.t)
  if not m:continue
  z=rest.fullmatch(x.t,m.end());t=norm(m['bearer'])
  if not z or norm(z['t'])!=t or norm(m['court'])!='with the sanction of the '+norm(z['ct']):continue
  if t!=norm(m['t1']) or t!=norm(m['t2']) or norm(m['c1'])==norm(m['c2']):continue
  res=unique(parts,t)
  if not res or any(scope.written.search(y.t) for y in parts):continue
  d,b=res
  if x==d or not all(p.scopes[x.c][k]==p.scopes[d.c][k]for k in ('in_force_from','in_force_to')):continue
  sec=re.match(r'\s*(\d+[a-z]?)',x.t,re.I)[1]
  # Leave unparsed scope alterations open; no local override search by number alone.
  conflict=rx(r'\b(?:(?:s\.?|sections?)\s*'+sec+r'\b|(?:this|the) definition\b|except for married|for (?:the )?purposes of .*?settlements?\b|full age\b.*?settlement)')
  # Express saving of contracts made under this section is not an override.
  saving=rx(r'\(b\) any contract made in pursuance of section '+sec+r'\.')
  if any(conflict.search(saving.sub('',y.t)) for y in parts if y!=x):continue
  if re.match(r'\s*(?:except|unless|but|provided|subject to|save|if|in relation to|other than|for the purposes)',d.t[b.end():],re.I):continue
  compile_pair(p,x,m,z,d,b,t)

def compile_pair(p,x,m,z,d,b,t):
 subject='settlor';event='making settlement';frame='immediate:'+x.c;action=norm(m['act'])
 def v(k,u='bool'):return Var(subject,k,u,event,frame)
 term=v('is '+t);age=v('age','years');df=dfn(d,b,term,age)
 def flag(g,k=None,kind='status',match=m):return p.atom(span(x,match,g),kind,v(k or norm(match[g])))
 def add(g,mode,e,match=m,**kw):return x.add(*match.span(g),subject,action,mode,e,frame=frame,when=event,**kw)
 role='is '+t;cls=[];filters=[]
 for i in ('1','2'):
  c='c'+i;k=norm(m[c]);is_group=p.atom(span(x,m,c),'category',v('male in male/female pair'),'=',k=='male');cls.append((k,span(x,m,c),is_group))
  guard=AND(is_group,flag('t'+i,role,'term'),p.atom(span(x,m,'g'+i),'number',age,'<',num(m['n'+i])))
  filters.append(guard)
 exclusion=add('except','exception',OR(*filters))
 power=flag('power','power over property','relation');own=flag('own','own property','relation')
 # Ownership is independently sufficient; the proviso cuts off only the power route.
 restricted=flag('restricted','express bar on exercise',match=z)
 carve=add('restricted','exception',AND(power,restricted,NOT(own)),z)
 capacity=AND(flag('bearer',role,'term'),OR(flag('now','upon marriage'),flag('plan','in contemplation of marriage')),flag('court'),OR(own,power))
 permit=add('permit','may',capacity,links=[('except',r.id,r.source)for r in (exclusion,carve)])
 if not hasattr(p,'capacity'):p.capacity=[]
 p.capacity.append((df,permit,exclusion,carve,cls))

def asks(p):
 for df,r,e,a,cls in getattr(p,'capacity',[]):
  rs=[df,r,e,a];issues=list(dict.fromkeys(i for u in rs for i in u.open))
  pos=(r.source.label(),r.guard);carve=(a.source.label(),NOT(a.guard));excl=(e.source.label(),NOT(e.guard))
  for k,s,c in cls:
   group=(s.label()+' case: '+k,c)
   controls=[('permit without term requirement',AND(c,*r.guard[2:],NOT(e.guard),NOT(a.guard))),('without age exclusion',AND(c,r.guard,NOT(a.guard))),('exclusion active',AND(c,r.guard,e.guard,NOT(a.guard))),('power restriction active in isolation',AND(c,r.guard,a.guard))]
   yield Ask('capacity:'+k,[pos,group,excl,carve],'unsat',controls,[u.id for u in rs],issues,[df.source.label()])
