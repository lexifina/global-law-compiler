from pathlib import Path
import sys,re
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from text import scan,CHECKS

def examples(i):
 p='§ '+str(i)+'. '
 yield 'na-05','pt','Rectificação','Onde se lê «o presente decreto» deve ler-se «a presente lei».','lei','decreto'
 yield 'na-12','fr','Rectificatif',f'Au lieu de : « puissance : {i} kW », lire : « puissance : {i} W ».',' W',' kW'
 yield 'na-15','pt','Rectificação','Onde se lê «pode renovar» deve ler-se «pode revogar».','revogar','renovar'
 yield 'nb-03','de','Notarordnung','oder einen sonstigen Ersatzberechtigten auf ihn über','Ersatzberechtigten','Ersatzverpflichteten'
 yield 'nb-06','en','Appeal','The omission of the words was a clear drafting error when the section was transposed from the previous Act.','drafting error','policy choice'
 yield 'nc-02','fr','Avis','mardi 18 octobre 1995','mardi','mercredi'
 yield 'nc-03','hr','Pravilnik',f'({i}) Prvo.\n({i}) Iznimno od stavka {i}. ovoga članka',f'({i}) Iznimno',f'({i+1}) Iznimno'
 yield 'nc-06','it','DECRETO 28 maggio 1983','Dato a Roma, addi 28 marzo 1983','marzo','maggio'
 yield 'nd-04','ja','条例',f'表示面積{i}メートルにつき1年','メートル','平方メートル'
 yield 'nd-05','ja','規則','令和元年4月1日から施行する。','4月','5月'
 yield 'blank','me','Pravilnik','(SL L 228, XX.9.2023, str. 39.)','XX','02'
 yield 'relic','ja','宇治市公共施設条例','この条例は、松本市（以下「市」という。）が行う','松本市','宇治市'
for i in range(2,42):
 for k,l,title,t,old,new in examples(i):
  raw='§ '+str(i)+'. '+t
  def flag(s):
   if not re.search(CHECKS[k]['gate'],s):return []
   return list(scan(s,l,'local','a#sig','a',cc='it' if l=='it' else 'jp',title=title,enabled={k}))
  got=flag(raw);assert got,(k,raw)
  for key,a,b,rank,why in got:assert key==k and raw[a:b] and 0<=a<b<=len(raw) and 0<=rank<=100
  assert not flag(raw.replace(old,new)),(k,'clean',raw.replace(old,new))
print(len(CHECKS),'checks x 40 planted and clean twins OK')
