from units import *
examples=[('en','sixty-three days',63),('de','gemäß dreißig Tagen',30),('de','fünfundzwanzig Jahren',25),('en','45 HOURS',45),('fr','vingt et un mois',21),('fr','dix-sept ans',17),('ru','90 дней',90),('hi','४० दिन।',40),('kk','12 жыл',12)]
for l,s,v in examples:
 a,b=paired(s,l);assert len(a)==1 and a[0][1]==v,(l,s,a)
for s in ['4.5 years','3-5 days','twenty four days','one hundred and twenty days','one hundred and three months','twenty four weeks','10 000 years','000 hours','7 days and a half','12/13 months','1200 days','8 hours and one quarter','sixty-one daysabc','one quarter two days','thousand three months','two half days','adjacentfour days','adjacent٣ days','(days) 2020','10th day','five\nyears','2.d hours','13 % days']:
 assert not regex(s,'en') and not spans(s,'en'),s
for s in ['quatre-vingt-dix jours','cent vingt ans','vingt et un jours et demi','un demi jours','trois mille cent cinquante ans']:
 assert not regex(s,'fr') and not spans(s,'fr'),s
n=0
for l in W:
 for w,v in {**A[l],'399':399}.items():
  if not v:continue
  for suffix,unit in W[l].items():
   x=w+'\u00a0'+suffix;p='ß. ';s=p+x+'.'
   a,b=paired(s,l);assert a==[[unit,v,len(p),len(s)-1]] and b[0][1]==v,(s,a,b);n+=1
print(n,'combinations,',len(examples),'hand checks,27 exclusion checks')
