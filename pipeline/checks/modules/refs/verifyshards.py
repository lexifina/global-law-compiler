import json,sys,glob,collections
from pathlib import Path
Q=Path('../types-text')
changes=set();man=json.load(open(Q/'manifest.json')); mm={(x['part'],x['unit']):x for x in man['units']};ok=set()
for part in sys.argv[1:]:
 rows=[x for f in (Q/(part+'out')).glob('s*.json') for x in json.load(open(f))]
 n=0
 for x in rows:
  key=x['part'],x['unit'];assert key not in ok;ok.add(key)
  if x.get('err') or x.get('fault') or x.get('diff') or x.get('sig')!=x.get('old'):
   changes.add(key);n+=1
 print(part,'units',len(rows),'changed/error',n,'total',sum(sum(c[-1] for c in x.get('counts',[])) for x in rows),'frozen',sum(sum(mm[x['part'],x['unit']]['levels'].values()) for x in rows))
print('missing',len(set(mm)-ok),'changed',len(changes));json.dump(sorted(changes),open('+'.join(sys.argv[1:])+'.changes','w'))
