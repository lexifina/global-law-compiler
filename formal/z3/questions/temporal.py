"""Role-sensitive dates. These are factual subquestions; effect and redirect scope are not inferred."""
from bind import *
import re,datetime as dt,calendar,copy
months='January February March April May June July August September October November December'.split()
units='Gregorian civil days; day 1 is 0001-01-01. Compare the named days only.'

def syntax(k,s,t,u=None):
 def date(h,i,j,v,why):return A(h,i,j,v.toordinal(),why+' '+v.isoformat())
 if k=='sunset':
  m=re.fullmatch(r'This (Act|section) shall (?:remain|continue) in force until the ((\d{1,2})(st|nd|rd|th) day of (\w+), (\d{4})),? and shall then expire',s);require(m and re.fullmatch(r'As of \d{4}-\d\d-\d\d',t),'stated expiry and clock')
  n=int(m[3]);require(m[4]==({1:'st',2:'nd',3:'rd'}.get(n%10,'th') if not 11<=n<=13 else 'th'))
  a=dt.date.fromisoformat(t[6:]);b=dt.date(int(m[6]),months.index(m[5])+1,n)
  return [[date(1,6,len(t),a,'stipulated clock')],[date(0,*m.span(2),b,'printed end for this '+m[1])]]
 m=re.match(r'# Article \d+\s+Repeal(?: and transitional provisions)?\s+Directive (?:\(EU\) )?((?:\d{2}|\d{4})/(?:[1-9]\d{0,3}))(?:/EEC|/EC|/EU)? is repealed(?:,? for the Member States bound by this Directive,?)? with effect from (\d{1,2} (?:[A-Z][a-z]+) \d{4})(?=[. ,])',s);require(m,'no principal repeal')
 year,seq=m[1].split('/');year='19'+year if len(year)==2 else year;old=f'3{year}L{seq.zfill(4)}';require(t=='"celex":"'+old+'"','wrong instrument')
 if k=='ended':
  a=dt.datetime.strptime(m[2],'%d %B %Y').date()
  z=json.loads('{'+u+'}')['raw_register_dates'];row=[]
  for key,note in [('eiv','entry field'),('eov','end field')]:
   v,=z[key];require(u.count('"'+key+'"')==1);offset=u.index('"'+key+'":["')+8
   row.append(date(2,offset,offset+10,dt.date.fromisoformat(v),note))
  require(row[0][3].zfill(7)<=row[1][3].zfill(7),'backwards interval')
  return [[date(0,*m.span(2),a,'principal repeal takes effect on')],row]
 require(k=='replacement');n=re.fullmatch('Instrument carrying this article: (3[0-9]{4}L[0-9]{4})',u);require(n and n[1]!=old)
 r=re.search(r'References to the repealed Directive shall be construed as (?:references|being made) to (this Directive)(?=\.| and shall be read)',s);require(r and s.count('References to the repealed Directive')==1,'no simple redirect')
 return [[A(1,9,len(t)-1,1,'old '+old),A(2,*n.span(1),2,'carrying act '+n[1])],[A(0,*m.span(1),1,'identifies '+old),A(0,*r.span(1),2,'redirect to carrying act '+n[1])]]

# Pure integer serial day by completed years and months; bounds handled locally, no datetime arithmetic.
def serial(y,m,d):
 Y=y-1;ms=[31,28+int(y%4==0 and (y%100!=0 or y%400==0)),31,30,31,30,31,31,30,31,30,31]
 require(1<=y<=9999 and 1<=m<=12 and 1<=d<=ms[m-1]);return Y*365+Y//4-Y//100+Y//400+sum(ms[:m-1])+d

def tokens(k,s,t,u=None):
 def iso(p):
  require(len(p)==10 and p[4]==p[7]=='-');return serial(*map(int,p.split('-')))
 w=s.split()
 if k=='sunset':
  require(w[1] in ('Act','section') and w[3] in ('remain','continue') and w[:8:2]==['This','shall','in','until'] and w[5]=='force' and w[7]=='the')
  require(w[9:11]==['day','of'] and w[13:]==['and','shall','then','expire']);x=w[8];i=s.index(x);j=s.index(w[12])+4
  m=list(calendar.month_name).index(w[11].rstrip(','));n=int(x[:-2]);b=serial(int(w[12][:4]),m,n);a=iso(t.split(' ')[-1]);require(t.startswith('As of '))
  return [[B(1,t,len(t)-10,len(t),a)],[B(0,s,i,j,b)]]
 i=w.index('Directive')+1
 if w[i]=='(EU)':i+=1
 p=w[i].split('/');require(len(p) in (2,3) and w[i+1:i+3]==['is','repealed']);code=t.split('"')[-2];require(t.split('"')[1]=='celex' and len(code)==10 and code.startswith('3') and code[5]=='L')
 yr=int(p[0]);require(int(code[1:5])==yr+1900*(yr<100) and int(code[6:])==int(p[1]),'code mismatch')
 if k=='ended':
  j=w.index('from',i+3)+1;require(w[j-3:j-1]==['with','effect']);d,m,y=w[j:j+3];a=serial(int(y[:4]),list(calendar.month_name).index(m),int(d));start=s.index('from ')+5;stop=s.index(y,start)+4
  # flat scanner of the array slots; require singleton.
  row=[]
  for key in ('eiv','eov'):
   p=u.index('[',u.index('"'+key+'"'))+2;q=u.index(']',p)-1;require(u[p-1]==u[q]=='"' and q==p+10,'not singleton');row.append(B(2,u,p,q,iso(u[p:q])))
  return [[B(0,s,start,stop,a)],row]
 r=s.index('References to the repealed Directive ');idx=s.index('to this Directive',r+20)+3;j=idx+len('this Directive');require(s[j:].startswith(('.',' and shall be read')) and 'construed as' in s[r:idx]);off=s.index(w[i]);p=t.index(code)
 return [[B(1,t,p,p+10,1),B(2,u,len(u)-10,len(u),2)],[B(0,s,off,off+w[i].index('/')+len(w[i].split('/')[1])+1,1),B(0,s,idx,j,2)]]

reading={
 'sunset':('As if printed expiry inclusive, no later extensions; is the stipulated day after that date?','This is not a status claim. Ignore later law and savings for this comparison.'),
 'ended':('If the first repeal clause applies, is its stated effect date outside the old instrument’s register span?','Raw entry through raw end, both included by hypothesis. Neither field settles legal effect, transition or saving.'),
 'replacement':('Only at the level of instrument names, take this as the whole graph: do these words fail to give a route from the old name to the carrying act?', 'If this repeal governs the reference. Do not infer operative status or a route for a specific article: check correlation tables and savings separately.')}

def translate(q):
 k=q['type'];docs=q['docs'];require(k in reading and all(d['lang']=='en' for d in docs));args=[k,*[p['text'] for p in docs]]
 if k=='ended':
  def origin(p):return p['ref'].split(' @')[0],p['ref'].split(' #')[-1]
  require(origin(docs[1])==origin(docs[2]),'different register records')
 if k=='replacement':require(docs[0]['ref'].startswith(docs[2]['text'][-10:]+'#'),'wrong act')
 a=syntax(*args);b=tokens(*args)
 return combine(q,a,b,'1 means old directive, 2 means carrying directive' if k=='replacement' else units,reading[k],'role regex and calendar','slot scan and serial day')

def change(q,i,l,r):
 c=copy.deepcopy(q);p=c['docs'][i];s=p['text'];require(l in s);p.update(doc(s.replace(l,r,1),p['ref'],p['lang']));return c

def checks():
 def make(k,s,t,*extra):return dict(type=k,id='canary',source='control',docs=[doc(a,'32025L0008#case','en') for a in [s,t,*extra]])
 clock=make('sunset','This Act shall continue in force until the 29th day of February, 2000 and shall then expire','As of 2000-02-29')
 b='# Article 8\nRepeal\nDirective 2010/14/EU is repealed with effect from 13 April 2021.';r=' References to the repealed Directive shall be construed as references to this Directive.';t='"celex":"32010L0014"'
 z=make('ended',b,t,'"raw_register_dates":{"eiv":["2011-01-01"],"eov":["2021-04-13"]}')
 f=make('replacement',b+r,t,'Instrument carrying this article: 32025L0008')
 for q,v in [(clock,False),(change(clock,1,'02-29','03-01'),True),(change(clock,0,'2000','1900'),None),(change(clock,0,'until','from'),None),(z,False),(change(z,0,'13 April','14 April'),True),(change(z,0,'2021','2010'),True),(change(z,0,'2010/14','2010/41'),None),(change(z,2,'"2011-01-01"','"2011-01-01","2011-01-03"'),None),(change(z,0,'effect','application'),None),(f,False),(change(f,0,'this Directive.', 'this Directive and to Regulation 12.'),None),(change(f,0,'references to this Directive','references to something else'),None),(change(f,2,'0008','0009'),None)]:trial(q,translate,v)
 # A missing edge is not evidence of no route; bridge control tests the closed-graph positive separately.
 print('14 controlled cases, 3 signals, 3 clear, 8 abstentions')

def broken(c):
 d=copy.deepcopy(c['reader_card']);p=c['rows'][0][0];t=d['readback'];require(' '+p+' because' in t);d['readback']=t.replace(' '+p+' because',' '+str(int(p)+10)+' because',1);return d

def source():return read('timecards/sample.json')
if __name__=='__main__':batch('timecards',source,translate,checks,'back.json','h10',broken)
