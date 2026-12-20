import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent))
import cross,datetime,re,collections
import pyarrow.compute as pc,pyarrow as pa

hits=collections.Counter(); tested=collections.Counter();noise=collections.Counter()
def trials(k,lang,x,y,title='',act='',cc='pt'):
 for want,t in [(True,x),(False,y)]:
  r=cross.CHECKS[k];assert r['langs']=='*' or lang in r['langs']
  t='preamble ǽ. '+t
  z=list(cross.scan(t,lang,'national','1',act,cc=cc,title=title,enabled={k})) if pc.match_substring_regex(pa.scalar(t),pattern=r['gate']).as_py() else []
  if bool(z)!=want and tested[k]<2:print(k,want,t,z)
  for k1,a,b,s,_ in z:assert k==k1 and 0<=a<b<=len(t) and 0<=s<=100
  tested[k]+=1
  if z:(hits if want else noise)[k]+=1
for i in range(40):
 n=i+1
 a,ds=list(cross.PT.items())[200+i*3];date=datetime.date.fromisoformat(ds)
 def doc(x):
  d=date-datetime.timedelta(days=x);return f'Lei {n} publicada no Diário da República, 1.ª série, n.º {n}, de {d.day} de {cross.MON[d.month-1]} de {d.year}, saiu com erro.'
 trials('na-06','pt',doc(61+i),doc(60-i),act=a)
 def dms(x):return f'''zone {n}: {n}° {x:02d}' 21" N'''
 trials('na-07','en',dms(60+i),dms(59-i))
 def basis(x):return f'In der {x} ist die Angabe „§ {n} Abs. 2 Satz 1 Nr. 2“ durch die Angabe „§ {n} Abs. 2 Satz 1 Nr. 1“ zu ersetzen.'
 trials('na-08','de',basis('Eingangsformel'),basis('Tabelle'))
 def inf(x):return f'In parts 1812, 1816, 1819, and {n} revise all references;'.strip(';')+f' => In parts 1812, {x}1816, 1819, and {n} revise all.'
 trials('na-09','en',inf('1813, '),inf(''))
 def office(x):return f'Artigo {n} onde se lê «despacho do Ministro da Justiça» deve ler-se «despachos do Ministro da {x}»'
 trials('na-13','pt',office('Saúde'),office('Justiça'))
 def days(x):return f'onde se lê «no prazo de {n} dias» deve ler-se «no prazo máximo de {n} dias {x}»'
 trials('na-14','pt',days('úteis'),days('após a data'))
 def upd(x):return f'Berichtigung der Bekanntmachung der {x} der Verordnung Nr. {n}.'
 trials('na-16','de',upd('Neufassung')+' § 17 ist zu ersetzen.',upd('Neufassung'),title=upd('Neufassung'))
 def again(x):return f'Para os devidos efeitos se declara que a {x} n.º {n}/2003, publicada no Diário da República...'
 trials('na-17','pt',again('Declaração de Rectificação'),again('Lei'),title='Declaração de Rectificação n.º 01/2005')
 def pen(x):return f'de vermelding van artikel 2.{n} in de bijlage bij de Regeling handhaving is per 16 november 2023 {x} vervallen.'
 trials('nb-04','nl',pen('abusievelijk'),pen('uitdrukkelijk'))
 def vote(x):return f'§ {n} wurde {x} in der vom parlamentarischen Gesetzgeber beschlossenen Fassung verkündet.'
 trials('nb-05','de',vote('nicht'),vote('wie vorgesehen'))
 def twin(x):return f'{n}) dirba kitą valdybos jai pavestą darbą; {x}) dirba kitą valdybos jam pavestą darbą.'
 trials('nc-04','lt','\n'+twin(n),'\n'+twin(n+1))
 def power(x):return f'In exercise of the powers {x} on it by section {n} of the Public Transport Act 2022, the Minister makes the following rules.'
 trials('powers','en',power('conferred'),power('noted'))
 def promise(x):return f'The Minister {x} make regulations within {n} days following the adoption of this law.'
 trials('promised','en',promise('shall'),promise('may'))
 def dormant(x):return f'Section {n} has {x} been brought into force.'
 trials('neverstart','en',dormant('not yet'),dormant('now'))
print(len(tested),sum(tested.values()),hits,noise)
assert set(tested)==set(cross.CHECKS) and min(hits[k] for k in tested)==40 and not noise
