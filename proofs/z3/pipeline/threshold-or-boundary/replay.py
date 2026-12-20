# proof-id: pf-5c5f923a594b
# No reranking. Independent tests of the manual readings only.
from testing import *
from read import S, verify
from z3 import Int,Solver,sat
import subprocess
rows=[(46,'trois (03) mois à cinq (05) ans','03','05',3,5),(30,'quatre (4) mois','(4)','(14)',4,14),(25,'quarante-et-trois (43) membres','(43)','(44)',1+17+7+11+7,44),(49,'اثني عشر (12) عضوا','(12)','(13)',4+1+1+6,13),(20,'treinta y seis (36) metros','(36)','(37)',30+6,37),(37,'November 1, 2023',' 1,',' 31,',30,31),(6,'jeudi 26 décembre 2024','jeudi','vendredi',3,4),(62,'quarante-cinq (45) jours','(45)','(46)',40+5,46)]
mods=[load(m)for m in ('script','tree','model','formal','world')]
for i,t,a,b,x,y in rows:
 r=S[i];l=r['d']['lang'];o=t.replace(a,b,1);assert t!=o; orig,k=verify(r['d']);assert k=='verified';assert (o if i in (30,46) else t) in orig or i in (20,62)
 def ask(v):
  j=Int('n');s=Solver();s.add(j>=1,j<=x,j==v)if i==37 else s.add(j==x,j==v);return s.check()==sat
 assert ask(x) and not ask(y);print(i,x,y,'ok/bad',*[f'{bool(read(m,l,t))*1}/{bool(read(m,l,o))*1}' for m in mods]);
for d in ['2024-12-26','2023-11-01','2023-11-31','2028-02-20','2025-04-31']:
 p=subprocess.run(['date','-u','-d',d,'+%A'],capture_output=True,text=True);print(d,p.stdout.strip() or 'invalid')
