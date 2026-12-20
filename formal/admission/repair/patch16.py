from tiers import *
from groups16 import groups
F=Path('overlay16.json')
d={x['id']:x for x in base()};rows={x['id']:x for x in map(json.loads,gzip.open('verify16.gz'))};out=[]
seen={o['id']for n in ('','2','5','7','8','9','10','15all')for o in json.load(open('overlay'+n+'.json')) if 'L014'in o['clear']}
verify={x['id']:x for x in map(json.loads,gzip.open('span16.gz'))};g=groups();mine={s.split()[0]for s in open('held16.locks')};need(set(rows)==set(verify)and len(rows)==1086,'keys')
for i,r in rows.items():
 need(g[i]in mine and i not in seen and 'L014'in d[i]['codes'].split(),'set')
 if r['decision']!='propose literal':continue
 kind=r['facet'];need(kind in ('item','pair')and 'reason'not in r,'scope')
 why=('two adjacent same folded words; count constraint assumed'if kind=='pair'else'parent reference, line label supply set and membership; order a convention')
 out.append(dict(id=i,clear=['L014'],two_readings=True,used=False,search=False,reason='Literal only: '+why+'. Not scope, legal interpretation or grammar.',evidence=['READ16.md','freeze16.sha','locks16.sha','verify16.gz','span16.gz','read16.gz','refs16.gz']))
need(len(out)==64,'count');v,detail=partition(list(d.values()),{o['id']:o for o in out});print(v['sound'],v['strong'])
if not F.exists():dump(str(F),out)
need(out==json.load(F.open()),'drift')
