"""Stipulated projection onto distinct printed offence headings. Not a compliance test."""
from scenario import *
import re
names=['swindling','racketeering and extortion','counterfeiting and piracy of products','forgery of administrative documents and trafficking therein','forgery of means of payment','corruption']
items=r'(?:\d+\.? |[-•] |—\n\n)?([a-zA-Z ]+)[.,;]'
paths={'sl/276.5':'surrender','sl/9.14':'financial-penalty','sl/9.17':'custodial-sentence','cap/446':'probation','sl/9.19':'supervision','acts/32002F0584':'surrender','acts/32005F0214':'financial-penalty','acts/32008F0909':'custodial-sentence','acts/32008F0947':'probation','acts/32009F0829':'supervision'}
def test(label):return event('MT-authority','classify-'+label,'foreign-'+label+'-request','MT','offence-heading','same-case')
def alpha(i,d):
 t=d['text'];r=[];m=re.match(('eu/' if i else 'mt/')+r'([^#]+)#',d['ref']);require(m is not None);proc=paths[m[1]]
 require(re.fullmatch(items+'(?:\n{1,2}'+items+')*',t))
 for m in re.finditer(items,t):
  s=m[1].lower();require(s in names);r.append(A(i,*m.span(1),s.replace(' ','-'),'literal heading'))
 return test(proc),r

def beta(i,d):
 t=d['text'];r=[]
 act=d['ref'].split('#')[0].split('/')[-1];row={'276.5':'surrender','9.14':'financial-penalty','9.17':'custodial-sentence','446':'probation','9.19':'supervision','32002F0584':'surrender','32005F0214':'financial-penalty','32008F0909':'custodial-sentence','32008F0947':'probation','32009F0829':'supervision'};proc=row[act]
 tok=list(re.finditer('[^\\W\\d_]+',t.lower()));words=[m[0] for m in tok];pos=0
 while pos<len(words):
  match,=[n.split() for n in names if words[pos:pos+len(n.split())]==n.split()];end=pos+len(match);r.append(B(i,t,tok[pos].start(),tok[end-1].end(),'-'.join(match)));pos=end
 return test(proc),r

def translate(q):
 a=[];b=[];ea=[];eb=[]
 for i,d in enumerate(q['docs']):
  require(d['lang']=='en');x,y=alpha(i,d);u,v=beta(i,d);a.append(y);b.append(v);ea.append(x);eb.append(u);require(x['action']=='classify-'+q['procedure'])
 side='at least' if q['type']=='minimum' else 'exactly'
 return conditional(q,a,b,ea,eb,['MT','EU'],['Suppose Malta must include '+side+' the EU categories in this window for this procedure. Test the lists as given, not actual implementation.','Only the printed headings in each extract, one class per entry. Treat both as complete in this window. No inference about other categories or actual effect.'],('national','framework'))
def source():yield from read('mutual/sample.json')
def checks():
 from copy import deepcopy
 n=0
 for k in ('minimum','implementation'):
  opts=[False,True,k=='implementation',None,None,None,None,None]
  for z,truth in enumerate(opts):
   q=deepcopy(next(q for q in source() if q['type']==k));d=q['docs'][0];t=d['text']
   if z==1:t=t.split('\n',1)[1]
   if z==2:t+='\n25 Corruption.'
   if z==3:t=t.replace('and','or')
   if z==4:t='Except '+t
   if z==5:q['docs'][1]=list(source())[1]['docs'][1]
   if z==6:q['procedure']='other'
   if z==7:d['lang']='mt'
   d.update(text=t,sha=sha(t));trial(q,translate,truth);n+=1
 print(n,'controls')

def corrupt(c):
 d=c['reader_card'];s=d['readback'];x=c['rows'][0][0];u=s.replace('gives domestic '+x,'gives domestic corruption');p=u.rfind('from '+x) if c['type']=='minimum' else u.rfind('lists '+x);assert p!=-1;u=u[:p]+u[p:].replace(x,'corruption',1);assert u.count('corruption')==2
 return {**d,'readback':u}
if __name__=='__main__':batch('mutual',source,translate,checks,'back.json','independent panel mutual',corrupt)
