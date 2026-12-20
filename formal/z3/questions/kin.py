"""Grant under the stated kin clause alone. No claim of status."""
from scenario import *
import re
kin={'mother','father','maternal-grandmother'}
labels={'ke':'Kenya','pk':'Pakistan','ng':'Nigeria','ug':'Uganda','gh':'Ghana'}
starts={'ke':r'\(1\) A person is a citizen by birth if on the day of the person\'s birth, whether or not the person is born in Kenya, either the ',
'pk':r'Subject to the provisions of section 3 a person born after the commencement of this Act shall be a citizen of Pakistan by descent if his \[\^5\]\[',
'ng':r'\(1\) The following persons are citizens of Nigeria by birth, namely—.*; and\n\(c\) every person born outside Nigeria either of whose ',
'ug':r'The following persons shall be citizens of Uganda by birth—.*; and\n\(b\) every person born in or outside Uganda one of whose ',
'gh':r'A person is a citizen of Ghana by birth if he was born on 7th January 1993 or born after that date in or outside Ghana and at the date of his birth either of his '}
lex=r'(parents or grandparents|parents or one grandparent|mother or father|parents|parent)'
ends=r'\]? (?:of the person )?(?:was or is|is|was at the time of birth of that person) a citizen(?: of \w+)?(?: by birth| at the time of his birth)?[.:]'
family=['mother','father','maternal-grandmother']
def alpha(i,d,case):
 t=d['text'];cc=d['ref'].split('/')[0];m=re.fullmatch(starts[cc]+lex+ends,t,re.S);require(m is not None)
 terms=kin if 'grandparent' in m[1] else kin-{'maternal-grandmother'};x=int(cc in {case[u] for u in terms})
 e=event('child','acquire-on-birth','birth-to-'+'.'.join(case[u] for u in family),'third-state','yes-no','newborn')
 return e,[A(i,*m.span(1),x,'kin test for '+cc+', before any other routes')]

def beta(i,d,case):
 t=d['text'];w=list(re.finditer(r'\w+',t));v=[m[0] for m in w];cc,=[k for k,n in labels.items() if n in v];require(cc==d['ref'][:2]);j=max(j for j,x in enumerate(v) if x in ('citizen','citizens'));require(v[j-1]=='a' and ('outside' in v or 'whether' in v or 'descent' in v))
 p=max(j for j in range(j) if v[j] in ('parent','parents','mother'));require(v[p-1] in ('5','whose','his','the') and not {'not','except','unless','other','but','no'}&set(v[p:]))
 g=len([x for x in v[p:] if x.startswith('grand')]);l=p
 if g or v[p]=='mother':
  require(v[p+1]=='or');l+=2+(v[p+2]=='one');require(v[l] in ('father','grandparent','grandparents'))
 r=0
 for role in case:
  if role in ['mother','father'] or g==1:r+=case[role].upper()==d['ref'][0:2].upper()
 e=event('child','acquire-on-birth','birth-to-%s.%s.%s'%(case['mother'],case['father'],case['maternal-grandmother']),'third-state','yes-no','newborn')
 return e,[B(i,t,w[p].start(),w[l].end(),int(r>0))]
def translate(q):
 a=[];b=[];ea=[];eb=[];auth=[];case=q['case'];require(set(case)==kin)
 for i,d in enumerate(q['docs']):
  require(d['lang']=='en');auth.append(d['ref'][:2]);x,y=alpha(i,d,case);u,v=beta(i,d,case);a.append(y);ea.append(x);b.append(v);eb.append(u)
 require(len(set(auth))==2 and set(case.values())<=set(auth+['-']))
 return conditional(q,a,b,ea,eb,auth,['Trigger gives mother.father.maternal-grandmother citizenship by birth (not descent), since own birth, continuing (ke Kenya, gh Ghana, pk Pakistan, ug Uganda, ng Nigeria; - neither). Other ancestors neither. Birth outside both states, after commencement; legal parentage given.','Treat only the quoted kin tests as exhaustive for this experiment. Not actual citizenship or statelessness.'])

def source():yield from read('birth/sample.json')
def checks():
 from copy import deepcopy
 n=0
 for k in ['both','neither']:
  for z in range(7):
   q=deepcopy(next(q for q in source() if q['type']==k));d=q['docs'][0];t=d['text']
   if z==1:q['case'].update(mother='ke',father='gh')
   if z==2:q['case']['father']='ke'
   if z==3:q['case']['mother']='xx'
   if z==4:t=t.replace('is a citizen.', 'is not a citizen.')
   if z==5:t=t.replace('or father','and father')
   if z==6:d['ref']=d['ref'].replace('ke/','gh/')
   d.update(text=t,sha=sha(t));trial(q,translate,None if z>=3 else z==int(k=='both'));n+=1
 print(n,'controls')

def corrupt(c):
 d=c['reader_card'];s=d['readback'];x=c['rows'][0][0];v=str(1-int(x));u=s.replace('gives stateA '+x,'gives stateA '+v).replace('Are '+x,'Are '+v);assert u.count('gives stateA '+v)==1 and u.count('Are '+v)==1
 return {**d,'readback':u}
if __name__=='__main__':batch('kin',source,translate,checks,'back.json','independent panel kin',corrupt)
