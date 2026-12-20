"""Three premises; independent finite count of affirmative votes.
FR and PT head patterns drawn from BE 2014200333 + PT DL426-1982.
Carries NO claim that a tie (with casting vote) fails a legal majority.
"""
from run import solve
P='O conselho de administração '
J='La Commission '
F=J+'ne peut valablement délibérer que si au moins la moitié des membres sont présents. '+J+'prend ses décisions à la majorité des voix, la voix du président étant prépondérante en cas de parité des voix.'
H=P+'só poderá funcionar com a presença da maioria dos seus membros. 3 - As deliberações são tomadas por maioria dos votos dos membros presentes, cabendo ao presidente voto de qualidade.'
F1=J+'est composée de douze membres : six membres d\'expression française et six membres d\'expression néerlandaise.'
H1=P+'é composto por 5 membros, eleitos todos em assembleia geral por um período de 3 anos, renovável.'
E1='un (1) Directorio integrado por cinco (5) miembros.'
E='El Directorio sesionará con la mitad más uno de sus miembros, y sus decisiones serán adoptadas por mayoría simple de los mismos.'
def test(l,t,u):
 p,r,b,_=solve(dict(lang=l,pp=[dict(prov_id=str(i),text=v) for i,v in enumerate([t,u])]))
 assert b['result']=='sat'
 for v in r:
  assert v['verdict']=='UNKNOWN' and not v['hit'] and v['negative']['result']=='sat'
  if v['signal']:assert v['cvc5']['positive']==v['positive']['result']
 for a in p.atoms.values():
  s=a.source;assert s.words==p.text[s.clause].encode()[s.start:s.end].decode()
 return r

def check(l,t,u,n):
 a,z=test(l,t,u);assert a['positive']['result']=='sat'
 assert z['question'].kind=='support'
 live=any(3*yes<n and yes>k-yes and (k*2>=n if l=='fr' else k*2>n) for k in range(n+1) for yes in range(k+1))
 assert z['positive']['result']==('sat' if live else 'unsat'),(n,l,z)
 if n>=4:
  assert z['signal']==(not live),(n,l,z['reason'])
 if n<=3:assert not z['signal']
if __name__=='__main__':
 for n in range(1,41):
  check('fr',F1.split(' :')[0].replace('douze',str(n))+'.',F,n)
  check('pt',H1.replace('5',str(n)),H,n)
 check('fr',F1,F,12);check('pt',H1,H,5)
 assert len(test('es',E1,E))==1
 assert not test('es',E1.replace('(5)','(3)'),E)
 assert not test('pt',H1.split(',')[0]+' executivos com direito a voto e inclui mais dois membros sem direito a voto.',H)
 assert not test('fr',F1.replace(' membres :',' membres, sauf en urgence :'),F)
 assert not test('pt',H1,H.replace('administração','gestão'))
 assert len(test('fr',F1,F.replace('des voix,','des voix des membres présents et représentés,')))==1
 assert len(test('pt',H1,H.replace('maioria dos votos dos membros presentes','maioria')))==1
 print('40+40 cardinalities, 2 source fragments and 7 scope/denominator controls OK')
 G=E.split(',')[0]+'. Sus decisiones serán adoptadas por mayoría simple de votos.'
 for l,x,y in [('fr',F1.replace('La Commission est composée','Le Conseil est composé'),F.replace('La Commission','Le Conseil',1)),('fr',F1,F.replace('des voix,','des voix, sauf en cas de révocation,')),('fr',F1,F+' Ces règles ne sont pas applicables au budget.'),('fr',F1,'Par dérogation et en cas d’urgence : '+F),('fr',F1+' Une seconde commission est créée.',F),('pt',H1,H.replace('dos seus membros','dos seus membros em exercício')),('pt',H1,H.replace('presentes,','presentes, excepto na eleição,')),('pt',H1,'Enquanto durar o mandato anterior: '+H),('es',E1,G.replace('de votos.', 'de votos, salvo en el primer período.'))]:
  assert not any(z['signal'] or z['question'].kind=='support' for z in test(l,x,y)),(l,x,y)
 print('9 further limits OK')
