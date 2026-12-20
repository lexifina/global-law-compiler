from stage import annotate2,red
from datetime import date
import calendar
cases=('corroborated','publication','correct','impossible','third','unknown','blocked')
for i in range(40):
 y=1968+i;key=f'fr:loi:{y}:34';mode=f'{y}-05-20';alt=f'{y}-05-29';fresh=f'{y}-05-26';err=f'{y}-04-31'
 for j,c in enumerate(cases):
  r={'k':'nc-01','support':'held-no-date','target':[key,None,None],'why':f'{err if j==3 else alt}; 8/8 act-date {mode}'}
  h=['agrees' if j in (0,1,3) else 'opposes', (mode,mode,alt,mode,fresh,mode,mode)[j], alt if j==1 else fresh]
  if j==6:h=['blocked']
  assert annotate2(r,{key:h} if j!=5 else {})==c,(c,r)
 for cc,unit,t,ok in [('pt','pt','Regras gerais',1),('pt','pt','',0),('br','br','Regras gerais',0),('fr','fr','Loi de finances',0),('de','de','Einkommensteuer',0),('de','de','Strafprozessordnung',1),('tn','tn','الضريبة',0),('us','us-ok-local','General',0)]:
  assert red(dict(title=t,cc=cc,unit=unit,act=str(y),evidence='',support='notice'))!=bool(ok),(cc,t)
print('40 x 7 header branches; 40 x 8 policy cases OK')
