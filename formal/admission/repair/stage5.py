"""After blind freeze. Producer metadata joined only on pre-selected, in-scope documents."""
from receipts import *
w=Path('../../waves')
def stage():
 links={(a['channel'],a['id']):a['keys']for a in map(json.loads,gzip.open('link.gz'))if a['channel'] in ('w01','w06','w07')and 'keys'in a}
 v=json.load(open(w/'w06/places.json'));docs={x['id']:x for x in map(json.loads,open(w/'w07/readings.jsonl'))}
 data=json.load(open(w/'w01/reads.json'));out={}
 for (c,i),keys in links.items():
  if c=='w06':
   sides=[{k:v[i][side][k]for k in ('d','pos','t','low','val')}for side in ('lower','higher')]
  elif c=='w07':
   a=docs[int(i)];sides=[dict(d=a['doc'],x=a['x'],y=a['y'])]
  elif c=='w01':
   if int(i)not in [46,30,25,49,20,37,6,62]:continue
   sides=[dict(d=data[int(i)]['d'])]
  for row,key in zip(sides,keys,strict=True):
   m=row.pop('d');d={k:m[k]for k in ['file','start','end','sha']}
   need(H(json.dumps(d,sort_keys=True).encode())==key,'pointer');row['key']=key
   b=held(d['file']);row['ref']=dict(file=d['file'],**anchor(d,b));need(not blocked(b.decode()),'scope')
  out[c+':'+i]=sides
 print(collections.Counter(k[:3]for k in out));return json.dumps(out,sort_keys=True)+'\n'
if __name__=='__main__':
 p=Path('stage5.json');s=stage()
 if sys.argv[1:]==['write']:p.open('x').write(s)
 else:need(p.read_text()==s,'drift')
