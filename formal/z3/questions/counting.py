from bind import *
import re

def translate(q):
 s,t=[d['text'] for d in q['docs']];k=q['type'];q={**q,'title':'narrow'}
 if k=='feasibility':return choices(q,s,t)
 # Grammar: this template of fixed-size Chamber, no other numbers in member column vocabulary
 m=re.search(r'\bconsist of (One Hundred and Forty-four|[1-9][0-9]{2}) members\.$',s);require(m and s.count('members.')==1)
 v=int(m[1]) if m[1].isdigit() else 144
 h=re.search(r'Name Area Number of Members\b',t);require(h and t.count('Number of Members')<=2)
 parts=[]
 for z in re.finditer(r'\b(?:One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten)\b(?! Trees\b)',t):
  require(z.start()>h.end() and z[0] in ('Three','Four','Five'))
  parts.append(A(1,*z.span(),('Three','Four','Five').index(z[0])+3,'seat token'))
 a=[[A(0,*m.span(1),v,'section total')],parts]
 # Slot reader: parse from right neighbour; cardinals over full stream with named-place token
 require(s.endswith(' members.') and 'Dáil Éireann' in s);last=s[:-9].split(' of ')[-1];u=last.split();
 if len(u)==1:n=int(last)
 else:
  require(u[:3]==['One','Hundred','and'] and len(u)==4);x,y=u[3].split('-');n=100+{'Forty':40}[x]+{'four':4}[y]
 b=[[B(0,s,len(s)-9-len(last),len(s)-9,n)],[]]
 names='one two three four five six seven eight nine ten eleven twelve'.title().split();offset=0;tokens=list(re.finditer(r'\w+',t))
 for l,p in enumerate(tokens):
  if p[0] in names:
   if p[0]=='Three' and l+1<len(tokens) and tokens[l+1][0]=='Trees':continue
   b[-1].append(B(1,t,*p.span(),names.index(p[0])+1))
 notes=['Read all title-case Three/Four/Five except Three Trees as seats in the flattened schedule. No other quantities counted.','This assumes one count per constituency in print order. It tests seat arithmetic only, not geography, in-force status or proportionality.']
 if k=='allocation':
  qty=sum(int(x[3]) for x in parts);qty2=sum(int(x[0]) for x in b[1]);require(len(parts)>=2)
  a=[[A(1,*h.span(),qty,'sum the schedule counts: '+'+'.join(x[3] for x in parts))],a[0]]
  j=t.index('Name Area');b=[[B(1,t,j,t.index('Members',j)+7,qty2)],b[0]]
  notes[1]='Treat each scheduled seat as a claim on the interchangeable chamber places. No district or member eligibility constraints; total capacity only.'
 return combine(q,a,b,'whole seats',notes)

def choices(q,s,t):
 m=re.fullmatch(r'.*?\bmay\b.*?\b(\w+),? or ([^()\n]{1,70}?)(?:, | \()(but not both)',s,re.S);require(m and s.count(' or ')==1)
 # prohibition only; NOT obligation to choose
 a=[[A(0,*m.span(3),-1,'not the first'),A(0,*m.span(3),-2,'not the second')]]
 require(re.fullmatch(r'Require the first\.( Require the second\.)?',t))
 for y in re.finditer(r'first|second',t):a.append([A(1,*y.span(),1 if y[0]=='first' else 2,'given test demand')])
 # Recognizer reading from negation backward
 tok=re.findall(r'\w+',s);require(tok[-3:]==['but','not','both'] and tok.index('may')<tok.index('or')<len(tok)-4)
 j=s.rindex('but ');b=[[B(0,s,j,len(s),-v) for v in (1,2)]]
 for seg in t.split('.')[:-1]:
  x=seg.strip().split();require(x[:2]==['Require','the']);z=x[-1];j=t.index(z);b.append([B(1,t,j,j+len(z),['first','second'].index(z)+1)])
 return combine(q,a,b,'one use of the two named options, in their printed order',[
 'Read only the bar on taking both named sides of “or” together (first group: at least one must be absent). Do not require a choice.',
 'Add the hypothetical positive demand or demands as separate groups. All external conditions assumed met. Not a test of permission.'])
def source():
 for q in read('counts/sample.json'):
  yield q
  if q['type']=='totals':yield {**q,'id':q['id'].replace('T','A'),'type':'allocation'}
def checks():
 n=0
 for k in ['allocation','totals','feasibility']:
  for j in [0,1,2,3,4]:
   if k=='feasibility':
    s='A may take tea or milk, but not both';t='Require the first.'+' Require the second.'*(j%2)
    if j==2:s=s[:-3]
    if j==3:s=s.replace('tea','tea or coffee')
    if j==4:t=''
   else:
    s=f'Dáil Éireann shall consist of {100+j} members.';t='Name Area Number of Members'+' X. Five'*20
    if j==2:t+=' X. Six'
    if j==3:s=s[:-1]
    if j==4:t=t[:23]
    if k=='allocation' and j==1:t+=' X. Four'
   q=dict(type=k,id='demo',source='test',docs=[doc(s,'case','en'),doc(t,'case2','en')]);trial(q,translate,None if j>=2 else j==1);n+=1
 print(n,'controls')
def corrupt(c):
 d=c['reader_card'];s=d['readback']
 if c['type']=='feasibility':s=s.replace('choice:','choice:').replace('gives choice -1','gives choice 1').replace('Take -1','Take 1')
 else:
  v=c['rows'][0][0];s=s.replace(' '+v+' ',' 199 ')
 assert s!=d['readback'];return {**d,'readback':s}
if __name__=='__main__':batch('counts',source,translate,checks,'back.json','independent panel C',corrupt)
