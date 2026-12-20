"""Predeclared UK edition audit: acceptance suite for assignment to unique target, explicit article and operand.
No score interpretation, no changes to statute or application dates. Prohibit fallback to nearest neighbour.
"""
from edition import *
from collections import Counter
cx=Counter()
for i in range(60):
 yr=str(1980+i%27);n=str(5+i);typ=['regulation','article','rule'][i%3];T=['Regulations','Order','Rules'][i%3];title='The Regional Archives '+T+' '+yr;key='uksi/'+yr+'/'+str(i+1)
 a='the opening date '+n;b='the closing date '+n;q0='“' if i%2 else '"';q1='”' if i%2 else '"'
 lookup= Titles([(key,title),(key+'a',title.replace('Archives','Records'))]);s=f'In {typ} {n} of {title} for {q0}{a}{q1} substitute {q0}{b}{q1}.'
 assert lookup.get(s)=={key};assert lookup.get('From '+title+' and '+title.replace('Archives','Records'))=={key,key+'a'}
 assert not lookup.get(s.replace('Archives','Archive'));assert not lookup.get(s.replace(yr,yr+'1'))
 z=list(ops(s));assert len(z)==1 and z[0][0:4]==(typ,n,a,b);assert not list(ops(s.replace('substitute','retain')))
 assert not list(ops(s.replace(' for ',' or '+typ+' 5 for ')))
 assert not list(ops(s.replace(' for ',' of article 12 for ')))
 assert not list(ops(s.replace(' for ',' does not provide for ')))
 for expr,want in [(a,'old'),(b,'new'),(a+' and '+a,'repeated'),(a+' and '+b,'both'),(a+'0','missing'),('other','missing')]:assert state(a,b,expr)==want
 for pre in ['', '13. ', '13.—(1) ']:
  s2=f'{pre}After {typ} {n} insert the following {typ}— “{n}A. Local offices.”';assert list(add(s2))==[(typ,n,n+'a')];assert not list(add(s2.replace(n+'A','8Q')))
 for seq,w in [(f'{n}, {int(n)+1} and {int(n)+2}',True),(f'{n}, {n}A and {int(n)+1}',False),(f'{n} to {int(n)+2}',False),(f'{n}, {int(n)+2} and {int(n)+4}',False)]:assert adjacent(typ,n,n+'a',f'under {typ}s {seq}.')==w
 cx[typ]+=1
print(cx,'OK controlled assignments, negatives and insertions')
