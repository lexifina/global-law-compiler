from tiers import *
from groups16 import groups
rows={x['id']:x for x in map(json.loads,gzip.open('match17.gz'))};d={x['id']:x for x in base()};out=[];mine={x.split()[0]for x in open('held17.locks')};g=groups()
seen={o['id']for n in ('','2','5','7','8','9','10','15all','16')for o in json.load(open('overlay'+n+'.json')) if 'L014'in o['clear']}
need(len(rows)==712,'keys')
for i,r in rows.items():
 need(g[i]in mine and i not in seen and 'L014'in d[i]['codes'].split(),'set')
 if r['status']!='propose literal':continue
 need('reason'not in r and r['items'] and 'derived'in r,'scope')
 out.append(dict(id=i,clear=['L014'],two_readings=True,used=False,search=False,reason='Conditional numeral slots only. '+r['basis'],evidence=['READ17.md','freeze17.sha','bound17.sha','match17.gz','read17.gz','refs17.gz']))
need(len(out)==157,'count');v,detail=partition(list(d.values()),{o['id']:o for o in out});print(v['sound'],v['strong'])
if not Path('overlay17.json').exists():dump('overlay17.json',out)
need(out==json.load(open('overlay17.json')),'drift')
