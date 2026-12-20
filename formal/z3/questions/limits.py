"""Conditional power-head and outer-time comparisons. Never an inference from power headings to validity."""
from scenario import *
import re

def title(s):return s.lower().replace(' ','-')
def grant(n):return event('Estado','invoke-head','citation-of-art-149.1','ES','printed-heading','item-'+n)
headings='''legislación laboral
legislación procesal
legislación mercantil, penal y penitenciaria
nacionalidad
inmigración
emigración
extranjería
derecho de asilo
fomento y coordinación general de la investigación científica y técnica
bases y coordinación de la planificación general de la actividad económica
seguridad pública'''.splitlines()
def atom(s):return title(s).replace(',','')
# A grammar: split the actual enumeration by separators; exclude savings.
def es1(i,t):
 if not i:
  m=re.fullmatch(r'artículo 149\.1\.(\d+)\.ª de la Constitución(?: Española)?(?:,? que atribuye al Estado(?: (?:la )?competencia(?: exclusiva)?)?)? (?:en materia de |sobre las? |el )«?([\w ]+)»?\.?',t)
  require(m is not None);r=[m.span(2)]
 else:
  m=re.fullmatch(r'(\d+)\.ª (.*?)(?:[,;] sin perjuicio de .*)?\.',t);require(m is not None)
  v=m[2];g='; ' if '; ' in v else (', | y ' if v.startswith('Nacionalidad,') else None)
  r=[];x=m.start(2)
  for z in (re.split(g,v) if g else [v]):
   x=t.index(z,x);r.append((x,x+len(z)));x+=len(z)
 require(all(t[x:y].lower() in headings for x,y in r))
 return grant(m[1]),[A(i,x,y,atom(t[x:y]),'heading as printed, joining words and dropping commas') for x,y in r]
# B match longest heading names on words within the claim portion only.
def es2(i,t):
 w=list(re.finditer(r'\w+',t.lower()));v=[m[0] for m in w];p=v.index('ª');e=grant(v[p-1]);r=[]
 for j in range(p+1,len(w)):
  if v[j]=='sin':break
  for h in headings:
   a=re.findall(r'\w+',h)
   if v[j:j+len(a)]==a:r.append(B(i,t,w[j].start(),w[j+len(a)-1].end(),'-'.join(a)))
 return e,r

def powers(q):
 a=[];b=[];ea=[];eb=[]
 for i,d in enumerate(q['docs']):
  require(d['lang']=='es');t=d['text'];x,y=es1(i,t);u,v=es2(i,t);a.append(y);b.append(v);ea.append(x);eb.append(u)
 return conditional(q,a,b,ea,eb,['ES','ES'],['Suppose each enumerated head as printed is one class, including a coordinated phrase with one legislación as a single head.','Only test the asserted subject against headings in the named item before any savings. Not a full grant test or a decision on competence.'],('citation','constitution'))

# Upper bound projection; the case must match the more specific trigger. No implied permission to wait.
reasons=dict(sg='Refusal to sign the required bond.',ke='Ordinary court hours on an ordinary day at the deadline.',pk='Without warrant or special order.',bd='Without warrant or special order.',my='Refusal to give name and residence after non-seizable offence; identity remains unknown.',ug='Criminal suspicion. Treat the statutory test of unreasonable detention as an outer limit.')
def timeline(cc,travels):
 return event('custodian','end-preappearance-custody','continuous-arrest',cc,'hours-less-necessary-journey' if travels else 'elapsed-hours','same-unreleased-citizen')
def upper(i,t,cc):
 pattern=r'(?:within(?: a period of)?|exceed|beyond|later than—\n\(i\)|later than) (\d+|twenty[ -]four|forty[ -]eight) hours\b'
 hits=list(re.finditer(pattern,t));require(len(hits)==1);m=hits[0];v=m[1];v=int(v) if v.isdigit() else 24 if v.startswith('twenty') else 48
 require(re.search(r'arrest',t) and re.search(r'court|magistrate',t,re.I) and re.search(r'must|shall|to be brought',t))
 return timeline(cc,bool(re.search(r'exclu(?:sive of|ding) .{0,38}journey',t))),[A(i,*m.span(1),v,'outer time figure, hours, not permission to delay')]

def lower(i,t,cc):
 w=list(re.finditer(r'\w+',t.lower()));v=[m[0] for m in w];j=v.index('hours');k=j-1
 if v[k].isnumeric():n=int(v[k])
 else:
  n={'eight':8,'four':4}[v[k]];k-=1;n+={'forty':40,'twenty':20}[v[k]]
 require(set(v)&{'arrest','arrested'} and set(v)&{'court','magistrate'} and not set(v[max(0,k-6):])&{'minimum','least','never','may','extended','later-day'})
 require(not set(v)&{'unless-not','noncustodial','days','not-before'} and 'not within' not in t);require(v[k-1] in ('within','exceed','beyond','than','i','of'))
 return timeline(cc,'journey' in v),[B(i,t,w[k].start(),w[j-1].end(),n)]

def ceiling(q):
 a=[];b=[];ea=[];eb=[];ccs=[]
 for i,d in enumerate(q['docs']):
  cc=d['ref'].split('/')[0];require(cc in reasons and d['lang']=='en');t=d['text'];x,y=upper(i,t,cc);u,v=lower(i,t,d['ref'][:2]);a.append(y);b.append(v);ea.append(x);eb.append(u);ccs.append(cc)
 return conditional(q,a,b,ea,eb,ccs,['Continuous custody, adult citizen, arrest to first in-person appearance before competent judicial authority; same necessary travel. '+reasons[cc],'Compare numerical outer figures only. Assume appearance ends preappearance custody, no earlier release, no special order. Ignore tighter promptness duties for this test.'],('statute','constitution'))

def translate(q):return {'ceiling':ceiling,'powers':powers}[q['type']](q)
def source():yield from read('limits/sample.json')

def checks():
 from copy import deepcopy
 sample=list(source());n=0
 for k in ['powers','ceiling']:
  pair=[q for q in sample if q['type']==k]
  for z,truth in enumerate([False,True,None,None,None,None,None]):
   q=deepcopy(pair[0]);d=q['docs'][0];u=d['text']
   if z==1:u=u.replace('legislación laboral','legislación procesal').replace('24','72')
   if z==2:q['docs'][1]=pair[1]['docs'][1]
   if z==3:u=u.replace('7.ª','7a').replace('hours','days')
   if z==4:u=u.replace('atribuye','no atribuye').replace('within','not within')
   if z==5:u=u.replace('laboral','agraria').replace('excluding','including')
   if z==6:d['lang']='pt'
   d.update(text=u,sha=sha(u));trial(q,translate,truth);n+=1
 print(n,'controls')

def corrupt(c):
 d=c['reader_card'];s=d['readback'];u=c['rows'][0][0];p=c['type']=='powers';v='inmigración' if p else '96'
 s=s.replace(('gives subject ' if p else 'gives permitted ')+u,('gives subject ' if p else 'gives permitted ')+v).replace(('Is ' if p else 'local value ')+u,('Is ' if p else 'local value ')+v)
 assert s!=d['readback'];return {**d,'readback':s}
if __name__=='__main__':batch('limits',source,translate,checks,'back.json','independent panel limits',corrupt)
