"""Synthetic, jurisdiction profiles from completed published tests only. Independent least-vote oracle."""
from pathlib import Path as P
import hashlib,re,json,sys,collections
D=P('compose');sys.path.insert(0,str(D));from run import solve
from testcouncil import H1,H,F1,F,E1,E
cases=[]
def ask(tag,l,s,t,ns=(),quorum='strict',den='present',kind='grid'):
 p,r,b,c=solve(dict(lang=l,pp=[dict(prov_id=str(i),text=v)for i,v in enumerate((s,t))]));assert b['result']=='sat'
 v=[z for z in r if z['question'].kind=='support'];assert len(v)<2
 for z in r:
  assert not z['hit'] and z['verdict']=='UNKNOWN'
  if z['signal']:assert z['cvc5']['positive']==z['positive']['result']
 possible=[]
 for n in ns:
  m={'half':(n+1)//2,'strict':n//2+1,'2/3':(2*n+2)//3,'one':1}[quorum]
  k=(m if den=='present' else n)//2+1
  if 3*k<n and k<=m:possible.append([n,m,k])
 want=('sat' if possible else 'unsat') if ns else '?'
 val=v[0]['positive']['result'] if v else '?'
 cases.append(dict(tag=tag,lang=l,s=s,t=t,kind=kind,possible=possible,ns=list(ns),want=want,val=val,signal=bool(v and v[0]['signal']),open_reason=v[0]['reason'] if v else '',others=[(z['question'].kind,z['positive']['result'],z['signal'])for z in r if z not in v]))
G='El Directorio sesionará con la mitad más uno de sus miembros. Sus decisiones serán adoptadas por mayoría simple de votos.'
for n in range(4,25):
 s=F1.split(' :')[0].replace('douze',str(n))+'.'
 ask('two thirds','fr',s,F.replace('la moitié','les deux tiers'),[n],'2/3')
 ask('single','fr',s,F.replace('la moitié des','un de ses'),[n],'one')
 ask('PT max','pt',H1.replace('5','um máximo de '+str(n)),H,range(1,n+1))
 ask('PT disjoint','pt',H1.replace('5',f'{n} ou {n+2}'),H.replace('dos votos dos membros presentes','dos seus membros'),[n,n+2],den='total')
 ask('ES floor','es',E1.replace('cinco (5)',str(n)),G,[n])
for tag,l,s,t in [
 ('FR subjects','fr',F1.replace('La Commission est composée','Le Conseil est composé'),F.replace('La Commission','Le Conseil',1)),
 ('FR except vote','fr',F1,F.replace('des voix,','des voix, sauf en cas de révocation,')),
 ('FR extra','fr',F1,F+' Ces règles ne sont pas applicables au budget.'),
 ('FR always waiver','fr',F1,'Par dérogation et en cas d’urgence : '+F),
 ('FR alternate body','fr',F1+' Une seconde commission est créée.',F),
 ('PT subjects','pt',H1.replace('administração','gestão'),H.replace('administração','gestão').replace('As deliberações','As deliberações do conselho de administração')),
 ('PT active','pt',H1,H.replace('dos seus membros','dos seus membros em exercício')),
 ('PT extra','pt',H1,H.replace('presentes,','presentes, excepto na eleição,')),
 ('PT temporary','pt',H1,'Enquanto durar o mandato anterior: '+H),
 ('ES vague','es',E1,E),
 ('ES exception','es',E1,G.replace('de votos.', 'de votos, salvo en el primer período.')),
 ('ES other','es',E1,G.replace('El Directorio','El Consejo Directivo'))]:ask(tag,l,s,t,kind='guard')
path=P(__file__).with_suffix('.json');path.write_text(json.dumps(dict(files={k.name:hashlib.sha256(k.read_bytes()).hexdigest()for k in D.glob('*.py')},cases=cases),indent=1))
print(collections.Counter((z['tag'],z['val']==z['want'])for z in cases));print('signals in guard',[(z['tag'],z['val']) for z in cases if z['kind']=='guard' and z['signal']]);print('wrong definite answers',sum('?' not in (z['val'],z['want']) and z['val']!=z['want'] for z in cases))
