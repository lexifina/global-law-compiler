from tiers import *
from groups16 import groups
from pre19 import get,load
a,b,ids=get();out=load('overlay19')+load('overlay19b');d={x['id']:x for x in base()};mine={x.split()[0]for x in open('held19.locks')};g=groups()
seen={o['id']for n in ('','2','5','7','8','9','10','15all','16','17')for o in load('overlay'+n) if 'L014'in o['clear']}
need(len(out)==len({r['id']for r in out})==84,'keys')
for i in ids:need(g[i]in mine and i not in seen and 'L014'in d[i]['codes'].split(),'set')
need(all(r['id']in ids and r['clear']==['L014']for r in out),'scope')
v,detail=partition(list(d.values()),{o['id']:o for o in out});print(v['sound'],v['strong'])
