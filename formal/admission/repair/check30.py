"""Archive-only: no corpora, producer or extraction reruns."""
from receipts import *
M='pre16 freeze16 index16 freeze23 freeze24 freeze28 freeze30'.split()
def run(r):
 files=r['files'];seen=set();same=delta=0
 for m in M:
  for line in Path(m+'.sha').read_text().splitlines():
   old,f=line.split('  ',1)
   if f in files:
    a=files[f];seen.add(f);delta+=1
    need(a['before']==old and a['after']!=old,'preimage');current=a['after']
    need(f in ('input16.gz','whole16.gz','src16.gz','read16.gz','s23.gz','surface23.gz','s28.gz','surface28.gz','s30.gz','read30.gz'),'scope')
   else:current=old;same+=1
   need(H(Path(f).read_bytes())==current,'archive: '+f)
 need(len(seen)==10 and seen==set(files),'manifest coverage')
 deny=set(r['sha']);need(len(deny)==4 and len(set(r['ids']))==9,'blocklist')
 index={};linehash={}
 for f,a in files.items():
  data=gzip.decompress(Path(f).read_bytes()).splitlines(keepends=True)
  need(len(data)==a['kept'] and all(b.endswith(b'\n')for b in data),'length')
  keys=[];digest=[]
  need(set(a['removed'].values()).isdisjoint(H(b)for b in data),'retained')
  for b in data:
   v=json.loads(b);k=v['ref']['sha'] if f=='input16.gz'else v['key']if 'key'in v else v['source']['sha256']
   need(k not in deny,'sha');keys.append(k)
   if 'text'in v:
    t=v['text'].encode();need(H(t)==(v['ref']['span']if f=='input16.gz'else k),'encoded bytes')
   digest.append(H(b))
  if f!='input16.gz':need(len(set(keys))==len(keys),'duplicate')
  index[f]=keys;linehash[f]=dict(zip(keys,digest))
  n=a['kept']+len(a['removed']);need(all(str(int(k))==k and 0<=int(k)<n and re.fullmatch('[a-f0-9]{64}',v)for k,v in a['removed'].items()),'record')
  print(f,len(keys),len(a['removed']))
 linehash['src22.gz']={json.loads(b)['key']:H(b) for b in gzip.open('src22.gz')}
 need(deny.isdisjoint(linehash['src22.gz']),'v22')
 for x,y in [('src16','read16'),('s23','surface23'),('s28','surface28'),('s30','read30')]:
  x+='.gz';y+='.gz'
  need(index[x]==index[y] and set(files[x]['removed'])==set(files[y]['removed']),'paired sequence')
  need(linehash[x].items()<=linehash['whole16.gz'].items()|linehash['src22.gz'].items(),'surviving source lines')
 need(set(index['input16.gz'])<=set(index['whole16.gz']),'spans')
 print('unchanged',same,'superseded',delta)
if __name__=='__main__':run(json.load(open('retire30.json')))
