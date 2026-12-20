from groups16 import *
def refs():
 d=json.load(open('ledger20.json'));ids=[i for i,v in d.items() if 'manual'in v or 'other channel'in v];st=json.load(open('stage5.json'))
 for i in ids:
  if i!='w01:equal:6:0': yield i,[r['ref'] for r in st[i[:4]+i.split(':')[2]]]
def files():return sorted({r['file']for _,rr in refs()for r in rr})
def locks():
 gg=groups();own=check('held32.locks');need(all(gg[i]in own for i,r in refs()),'lock')
if __name__=='__main__':
 locks()
 for f in files():
  g=str(Path(f).parent/'README.md')
  try:print(f.split('/')[-1],safe(g).read_bytes()[:160].decode('utf8','ignore').replace('\n',' '))
  except Reject:print('unavailable',g)
def texts():
 for f in files():
  b=held(f); t=b.decode();need(not blocked(t)and not re.search('ضريب|ضرائب|رسوم|جمرك|جبائي',t),'exclude'); yield f,t
