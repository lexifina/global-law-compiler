"""Lookup and chain vocabulary. Only explicit text in a stated reconstruction; no inference of status."""
from bind import *
import temporal as tp
import re,datetime as dt,calendar,copy

def syntax(k,s,t,u=None):
 if k=='name':
  a=re.fullmatch(r'\(Formerly known as the ([A-Za-z ()-]+ Act) \(\d{4} Ed\.\)\)',s);b=re.fullmatch(r'This Act is the ([A-Za-z ()-]+ Act) \d{4}\.',t);require(a and b)
  return [[A(i,*m.span(1),'.'.join(re.findall('[A-Za-z]+',m[1])),why)] for i,m,why in [(0,a,'the explicitly former title'),(1,b,'title in section 1')]]
 if k=='extension':
  a=re.search(r'continue in force until the (\d{1,2}st day of March, \d{4}), and shall then expire\.$',s)
  b=re.search(r'AN ACT TO CONTINUE.*\[(\d{1,2}(?:st|nd|rd|th) March, \d{4})\.\]$',t);require(a and b and a[1].startswith('31st'))
  def day(i,m,fmt,why):
   w=m[1];d=dt.datetime.strptime(w,fmt).date()+dt.timedelta(days=int(i==0));return [A(i,*m.span(1),d.toordinal(),why+d.isoformat())]
  return [day(1,b,'%d'+b[1].split()[0][-2:]+' %B, %Y','bracket day used as start '),day(0,a,'%dst day of %B, %Y','day AFTER expiry ')]
 if k=='missing':
  a=re.match(r'^# Article \d+\s+Repeal(?: and transitional provisions)?\s+Directive (?:\(EU\) )?((?:\d{2}|\d{4})/[1-9]\d{0,3})(?:/EEC|/EC|/EU)? is repealed\b',s);b=re.fullmatch(r'"celex":"(3\d{4}L\d{4})"',t);require(a and b)
  y,n=a[1].split('/');v='3'+('19' if len(y)==2 else '')+y+'L'+n.zfill(4)
  return [[A(0,*a.span(1),v,'first repealed Directive as a document code')],[A(1,*b.span(1),b[1],'one linked register row')]]
 (p,q),(m,r)=tp.syntax('replacement',s,t,u)
 if k=='recursion':return [[m,r]]
 return [[A(r[0],r[1],r[2],2,'old reference follows the carrying instrument'),A(q[0],q[1],q[2],'T','the carrier itself is terminal yes by assumption')]]

def tokens(k,s,t,u=None):
 if k=='name':
  w=s.split();v=t.split();require(w[:4]==['(Formerly','known','as','the'] and v[:4]==['This','Act','is','the']);require(w[-3]==v[-2]=='Act')
  def span(i,st,words):
   lo=st.index('the ')+4;hi=st.rindex(' Act')+4
   return [B(i,st,lo,hi,'.'.join(' '.join(words).replace('-',' ').replace('(','').replace(')','').split()))]
  return [span(0,s,w[4:-2]),span(1,t,v[4:-1])]
 if k=='extension':
  start=t.rindex('[')+1;stop=t.index('.]',start);x,mo,y=t[start:stop].split();n=int(x[:-2]);suffix='th' if n in (11,12,13) else {1:'st',2:'nd',3:'rd'}.get(n%10,'th');require(x.endswith(suffix))
  z=tp.serial(int(y),list(calendar.month_name).index(mo.rstrip(',')),n)
  p=s.rindex('until the ')+10;r=s.index(', and shall then expire.',p);d,day,of,m,year=s[p:r].split();require(day=='day' and of=='of');e=tp.serial(int(year),list(calendar.month_name).index(m.rstrip(',')),int(d[:-2]))
  return [[B(1,t,start,stop,z)],[B(0,s,p,r,e+1)]]
 if k=='missing':
  w=s.split();j=w.index('Directive');c=w[j+1+int(w[j+1]=='(EU)')];y,n,*_=c.split('/');a=s.index(c);b=a+len(y)+1+len(n);v='3%dL%04d'%((int(y)+1900 if int(y)<100 else int(y)),int(n));z=json.loads('{'+t+'}')['celex'];p=t.index(z)
  return [[B(0,s,a,b,v)],[B(1,t,p,p+len(z),z)]]
 # No pre-built edges: find singular terminal clause and check its operands in the other direction
 w=u.split();c=w[-1];require(w[:-1]==['Instrument','carrying','this','article:'] and len(c)==10 and c[5]=='L');x,y=tokens('missing',s,t);require(x[0][0]==y[0][0]!=c)
 a=s.index('References to the repealed Directive ');b=s.index('to this Directive',a)+3;end=b+14
 require(s[a:b].split()[5:8]==['shall','be','construed'] and s[end:].startswith(('.',' and shall be read')))
 follow=B(0,s,b,end,2)
 if k=='recursion':return [[['1',*x[0][1:]],follow]]
 return [[follow,B(2,u,u.rindex(c),len(u),'T')]]
notes={
'name':('Title words case retained, punctuation and year removed', 'Compare this expressly former title with the one in section 1 only.', 'No aliases. Difference is normal history here, not wrong usage.'),
'extension':(tp.units, 'Treat old printed expiry as inclusive and the bracketed day as start for the next linked continuation.', 'Test dates only: assume the principal term is continued, no revival, savings, backdating or separate commencement.'),
'missing':('Directive codes; sector 3, year (19 before short years), L, four-digit serial', 'Does this one linked register row miss the principal Directive code?', 'Not a complete register, not a finding of actual absence; check for a wrong link first.'),
'recursion':('1 old Directive, 2 carrying instrument','At instrument level only, resolving an old reference depends on resolving “this Directive”. Take only the direct redirect.','Assume applicable, no other rules, unqualified reference and no article mapping. Not a conclusion about the actual reference network.'),
'solutions':('1 old Directive, 2 carrying instrument','Does a generic reference resolve to the carrying instrument? Assume the express redirect applies, and stop at the carrier itself.', 'Test uniqueness of these answers only. No other instruments, savings or article detail.')}

def translate(q):
 ds=q['docs'];k=q['type'];require(all(p['lang']=='en' for p in ds))
 if k=='name':require(ds[0]['ref'].split('#')[0]==ds[1]['ref'].split('#')[0] and '#legislative-history ' in ds[0]['ref'] and '#sec:1 ' in ds[1]['ref'],'pair one instrument')
 if k=='extension':
  years=[int(d['ref'].split('/')[2]) for d in ds if d['ref'].startswith('ie/acts/') and '-defence-forces-temporary-provisions-act-' in d['ref']];require(len(years)==2 and years[0]+1==years[1],'check linkage')
 if k in ('solutions','recursion'):require(ds[0]['ref'].startswith(ds[2]['text'][-10:]+'#'),'wrong carrying act')
 args=[k,*[x['text'] for x in ds]];units,*readings=notes[k]
 return combine({**q,'title':'narrow'},syntax(*args),tokens(*args),units,readings,'clause regex','word slots')

def source():return read('chain/sample.json')
def checks():
 def first(k):return next(q for q in source() if q['type']==k)
 a,b,c,d,e=map(first,notes);f=tp.change
 # derived fixtures only, not routed source questions
 n=f(f(a,0,'Appraisers and House Agents','Air'),1,'Appraisers','Air');z=f(b,0,'March, 1925','March, 1924');m=f(f(c,0,'70/156','92/1'),1,'1970L0156','1992L0001')
 checks=[(n,False),(f(n,0,'Air','Air Mail'),True),(f(n,1,'This Act','No Act'),None),(z,True),(f(b,1,'26th','31st'),False),(f(z,1,'26th','32nd'),None),(m,False),(f(m,1,'0001','0002'),True),(f(m,0,'is repealed','is modified'),None)]
 for q in d,e:checks += [(f(q,0,'April','March'),False),(f(q,0,'to this Directive','to that Directive'),None),(f(q,2,'0046','0047'),None)]
 for q,r in checks:trial(q,translate,r)
 from fast import solve,replay
 from logic import typecheck
 for k,rows,v in [('fixed',['2','-1'],True),('fixed',['2','1'],True),('fixed',['2','F'],False),('cycle',['1','2','2','1'],True)]:
  x=typecheck(k,[rows]);assert solve(k,x)==replay(k,x,len(rows))==v
 print('15 translation controls; 4 system controls')

def broken(c):
 d=copy.deepcopy(c['reader_card']);p=c['rows'][0][0];t=d['readback'];n={'solutions':'-2','recursion':'2','name':p+'.Rules','extension':'42','missing':p[:-1]+'3'}[c['type']];require(n!=p and ' '+p+' because' in t);d['readback']=t.replace(' '+p+' because',' '+n+' because',1);return d
if __name__=='__main__':batch('chain',source,translate,checks,'back.json','h20',broken)
