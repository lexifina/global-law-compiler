import sys,json,hashlib,re,pathlib
sys.path.insert(0,'../kit')
from links import source,pairs
out=pathlib.Path('conjunction');accept=set('de mx pe it pl kr jp ru in bd gh ug zw lk ng tz ch ca ke za es'.split());pool=[]
def add(d):
 t=source(d);assert d['cc'] in accept|{'un'}
 assert not re.search(r'\b(?:Mr|Mrs|Ms|Dr|Prof|Hon|Sir|deceased)\b|[A-Z]\.[A-Z]\.',t)
 card=dict(id=f'P{len(pool):02}',ref=d,text=t,hash=hashlib.sha256(t.encode()).hexdigest());pool.append(card)
for row in pairs('treaty'):
 if row['kind']=='subject_pair' and row['second']['prov_id']=='iccpr#art:9':
  if not pool:add(row['second'])
  assert row['second']==pool[0]['ref'];add(row['doc'])
print(len(pool),sum(len(t['text']) for t in pool))
for name,x in [('held',json.dumps(pool,ensure_ascii=False,sort_keys=True)),('cards','\n'.join(f"### {p['id']} ({p['ref']['cc']})\n{p['text']}\n" for p in pool))]:
 print(name,len(x.encode()),hashlib.sha256(x.encode()).hexdigest());(out/name).open('x').write(x)
