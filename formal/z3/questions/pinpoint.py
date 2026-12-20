"""English Article → clause → item. One held edition by hypothesis. Not a resolver for imported provisions."""
from bind import *
import re

def source():return read('pin/sample.json')

def syntax(k,s,label,t):
 m,=re.finditer(r'\bArticle\s+(\d+)\s*\((\d+)\)(?:\s*\(([a-z])\))?',s)
 require(label==m[1]+'.','article heading');j=3 if m[3] else 2;tail=s[m.end():];require(not re.match(r'\s*(?:\(|to\s*\()',tail),'deeper or range')
 if k=='destination':
  require(not m[3] and t.startswith('('+m[2]+') '),'use the entire named clause')
  a=re.search(r'\b(grounds?|principles|criteria|day|courts|matter)(?: of discrimination)?(?: specified or contemplated| specified| mentioned| contemplated| set out| established as required)? in $|\b(courts) established as required by $',s[:m.start()]);require(a is not None,'no promise')
  b=re.search(r'\b(ground), including\b|following (principles|criteria|matters)\b|\b(Tuesday) in August\b|establish (courts) with\b',t.split('\n')[0]);require(b is not None,'no type')
  def cat(d,r):
   i=r.lastindex;w=r[i].lower().rstrip('s');return [A(d,*r.span(i),'day' if w=='tuesday' else w,'item class only')]
  return [cat(0,a),cat(2,b)]
 parts=list(re.finditer(r'^\(([a-z0-9]+)\)',t,re.M));nums=[x for x in parts if x[1].isdecimal()];require(nums and nums[0].start()==0 and all(r[1].isalpha() or r[1].isdecimal() for r in parts),'clause layout')
 require([int(x[1]) for x in nums]==list(range(1,len(nums)+1)),'irregular or displaced markers')
 if j==3:
  i=int(m[2]);require(1<=i<=len(nums));z=nums[i-1].start();end=nums[i].start() if i<len(nums) else len(t)
  nums=[x for x in parts if z<x.start()<end];require(nums and all(x[1]==chr(97+r) and r<8 for r,x in enumerate(nums)),'Roman or ambiguous')
 return [[A(0,*m.span(j),m[j],'last single component')],[A(2,*x.span(1),x[1],'line label') for x in nums]]

def tokens(k,s,label,t):
 pat=r'[0-9]+|[a-zA-Z]+|[^\s]';tok=list(re.finditer(pat,s));v=[m[0] for m in tok];require(v.count('Article')==1);i=v.index('Article');u=v[i:];require(u[1]+'.'==label and u[2]=='(' and u[4]==')')
 p=6 if u[5:6]==['('] else 3
 if p==6:require(u[7]==')' and len(u[p])==1 and u[p].isalpha())
 if u[p+2:p+3]==['('] or u[p+2:p+4]==['to','(']:raise ValueError('qualified')
 if k=='destination':
  require(p==3 and t.partition(')')[0]=='('+u[3]);a={'grounds':'ground','principles':'principle','criteria':'criteria','courts':'court','day':'day','matter':'matter','ground':'ground'}
  z={'matters':'matter','ground':'ground','criteria':'criteria','Tuesday':'day','courts':'court','principles':'principle'}
  def item(d,string,seq,lex):
   m,=[m for m in seq if m[0] in lex];return [B(d,string,*m.span(),lex[m[0]])]
  return [item(0,s,tok[max(0,i-7):i],a),item(2,t,re.finditer(pat,t.partition('\n')[0]),z)]
 at=0;prefix=0;out=[];letter=97
 for row in t.splitlines(True):
  if row.startswith('('):
   w,par,rest=row[1:].partition(')');require(par and rest.startswith(' ') and w.isalnum(),'marker')
   if w.isdigit():
    prefix+=1;require(str(prefix)==w,'ambiguous clause')
    if p==3:out.append(B(2,t,at+1,at+1+len(w),w))
   elif p==6 and str(prefix)==u[3]:
    require(w==chr(letter) and w<'i','other markers');letter+=1;out.append(B(2,t,at+1,at+2,w))
  at+=len(row)
 require(prefix and out);return [[B(0,s,*tok[i+p].span(),u[p])],out]

def translate(q):
 k=q['type'];x=[d['text'] for d in q['docs']];s,n,t=x;require(k in ('destination','pinpoint') and all(d['lang']=='en' for d in q['docs']))
 loc='Assume the article with heading '+n+' in the supplied edition. '
 if k=='destination':notes=[loc+'Compare only the promised class of item with the kind of information in the specified clause, not scope, completeness or effect.','Read a named weekday as supplying a day and use singular class names. Assume no forwarding.'];unit='kind of item'
 else:notes=[loc+'Only the last marker at the cited level: assume the supplied text is complete, line-initial markers are labels.','Do not infer that a matching marker is the intended destination or the right version.'];unit='marker'
 return combine(dict(q,title="narrow"),syntax(k,*x),tokens(k,*x),unit,notes,'marker grammar','ordered lines and word positions')

def corrupt(c):
 d=c['reader_card'];old=c['rows'][0][0];v='z' if c['type']=='pinpoint' else 'fee'
 tag='promised' if c['type']=='destination' else 'cited';return dict(d,readback=d['readback'].replace('gives '+tag+' '+old+' ', 'gives '+tag+' '+v+' ').replace('Is '+old+' missing','Is '+v+' missing').replace('value '+old+' differ','value '+v+' differ'))

def tests():
 def run(i,x,y,v,n='8.'):
  q=dict(id=i,type='destination' if i[0]=='d' else 'pinpoint',source='control',docs=[doc(t,'control','en') for t in (x,n,y)])
  trial(q,translate,v)
 t='(1) Title\n(2) Examples\n(a) value\n(b) value'
 for j,v in [('(3)',True),('(2)',False),('(2)(a)',False),('(2)(c)',True),('(1)(a)',None),('(9)(b)',None),('(2)(a)(i)',None),('(2)(a) to (c)',None)]:run('p'+j,'Article 8'+j,t,v)
 for bad in [t+'\n(2) again',t+'\n(i) unparsed',t.replace('1','A'),t.replace('(a)','(f)'),t.replace('(2)','(A)')]:run('pb','Article 8 (2)(b)',bad,None)
 for item,v in [('courts',True),('principles',False),('value',None)]:run('d'+item,'the '+item+' in Article 8 (2).','(2) the following principles—',v)
 run('ph','Article 8(1)',t,None,'7.');run('dc','the courts in Article 8(1)','(2) establish courts with',None)
if __name__=='__main__':batch('pin',source,translate,tests,'back.json','blind-h16',corrupt)
