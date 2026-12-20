# proof-id: pf-f634cf88e918
""""""
from pathlib import Path
import sys,hashlib,json,z3 as z
root=Path(__file__).resolve().parent
pre=(root/'prereg/1.md').read_bytes()
assert hashlib.sha256(pre).hexdigest()=='f1a8c7a821c4313bbf32c690f0dbba9383222729d78469908fefa9feae1bb67e'
assert z.get_version_string()=='5.5.0'
seed=int(sys.argv[1]);print('Z3',z.get_version_string(),'seed',seed)
for record,res in zip((root/'places.jsonl').read_text().splitlines(),(root/'resolved.jsonl').read_text().splitlines(),strict=True):
 r,offset,digest,q=json.loads(record);d=json.loads(res)
 assert d['status']=='RESOLVED' and r['provision_key']==d['provision_key']
 assert q.encode() in pre and hashlib.sha256(q.encode()).hexdigest()==r['quote_sha256']==d['quote_sha256']
# One registered Comunidad de Regantes, irrigation only. Total = own = irrigable land.
# Positive whole hectares through first two relevant bands only. Other types of user
# can be present; they do not choose the irrigation seats. Strongest case for filling:
# unlimited nominees; one valid elector is enough to elect all grouped seats.
h,n=z.Ints('ha seats'); direct,elector=z.Bools('direct elector')
def test(label,constraints,want):
 s=z.Solver();s.set(random_seed=seed);s.add(*constraints);a=s.check();assert a==want
 print(label,a,('ha='+str(s.model()[h])+' seats='+str(s.model()[n])) if a==z.sat else '')
for table in [False,True]:
 # 41(c) "superficie mayor de 3.000 hectáreas". Sensitivity: privilege table
 # "3.000 y 10.000 hectáreas | 2" over the qualifier for allocation only.
 individual=h>=3000 if table else h>3000
 # 41(d) "agrupación de las restantes"; "0 y 3.000 hectáreas | 1".
 # Singleton receives the whole group's representation, no splitting or rounding.
 base=[h>=100,h<=10000,n==z.If(individual,2,1),n>0]
 # 42(1) "se realizará conforme a los siguientes procedimientos". Only c,d
 # concern this user class. c: "superficie mayor de 3.000 hectáreas";
 # d: "superficie propia inferior a 3.000 hectáreas a que se refiere el artículo anterior".
 # "Todos los compromisarios ... elegirán" requires an elector, not self-election
 # by an empty set (at least one vote available at >=100 ha if admitted).
 guards=[z.Implies(direct,h>3000),z.Implies(elector,h<3000)]
 fill=[z.If(individual,direct,elector)]
 print('table priority' if table else 'prose priority')
 test('allocation',base+[h==3000],z.sat)
 # Derive the gap, do not just assume 3000. For the allocated route, neither
 # failing its necessary condition nor absence of delegates is a discretionary refusal.
 gap=z.If(individual,h<=3000,h>=3000)
 test('uncovered',base+[gap],z.sat)
 test('another gap',base+[gap,h!=3000],z.unsat)
 test('fill exact',base+guards+fill+[h==3000],z.unsat)
 for v in [2999,3001]:test('control',base+guards+fill+[h==v],z.sat)
 # Delete only the surface qualifier on the applicable route, not the requirement
 # of designation, number of seats, type of electors or competing route's guard.
 del guards[0 if table else 1]
 test('delete '+('42c area' if table else '42d area'),base+guards+fill+[h==3000],z.sat)
