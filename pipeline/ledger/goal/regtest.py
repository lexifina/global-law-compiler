from reglint import audit
import hashlib,json
from pathlib import Path
from collections import Counter
for yr in range(2014,2024):
 e=dict(status='in_force',asof=f'{yr}-01-01',whole=True);n=dict(changed='2010-01-01',issued=f'{yr}-01-01',old='Regional Archive',new='District Archive')
 for t in ['This Act shall expire on 2011-01-01.','This Act ceases to have effect on 4 May 2010.']:assert audit('exp','en',e,t)
 for t in ['This regulation expires on 2027-01-01.', 'This Act expires on 2009-03-05 unless extended.', 'The deadline under this Act expires on 2000-01-01.']:assert not audit('exp','en',e,t)
 assert audit('name','en',n,'The Regional Archive shall approve maps.')
 for t in ['The District Archive shall receive the papers.','Maps shall be sent to the former Regional Archive.','The Regional Archive shall be renamed from 2007-01-02.']:assert not audit('name','en',n,t)
print('DEV OK')
def evaluate():
 from challenge import pairs
 rows=list(pairs());by=Counter();stats=Counter();digest=hashlib.sha256(json.dumps(rows,sort_keys=True).encode()).hexdigest();print('fixture',digest)
 for r in rows:
  for key in ('fault','clean'):
   k,l=r['kind'],r['lang'];result=audit(k,l,r['facts'],r[key]);by[k,l,key]+=bool(result);stats[k,key]+=bool(result);stats[k,'n']+=key=='fault'
 print(stats);print(sorted(by.items()))
if Path('challenge.py').exists():evaluate()
