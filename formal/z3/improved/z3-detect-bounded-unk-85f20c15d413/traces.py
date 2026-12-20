"""Software channels only. Synthetic probes for two actual routes, not new readings."""
from inputs import *
from credit import direct
from collections import Counter,defaultdict
import regex,dataclasses,types,calendar
flag=direct();base=P('../../../../detect')

def parser():
 def load(file,key):
  raw=file.read_bytes();assert H(raw)==key
  return lambda i,j:''.join(raw.decode().splitlines(True)[i-1:j])
 r=load(base/'replay.py','1829c300e50dd7074263cd1efa6b0210f05bfd5b467791d0ceb648cc6b28a98e')
 s=load(base/'../waves/w01/shared.py','62596825303e1e891ec0dafb25c28294d501a7b0979be704300a812e4f8b895a')
 w=load(base/'wave_bridge.py','73b9bf9364af8043838e4122e25e37ef8257a1f2c83bfab7ccd10760ba2a8047')
 g=dict(re=re,regex=regex,dataclass=dataclasses.dataclass,UNIQUE={})
 # Isolated numeric proposal on ASCII ISO probes; no facts, locale, weekday, etc.
 exec(s(13,19)+s(61,104),g)
 def day(t,l):return g['calendar_events'](t,l,{}, {},re.compile(r'(?!)'),[])
 g.update(lex=types.SimpleNamespace(propose=day))
 exec(w(14,15)+w(19,20),g)
 g.update(w=types.SimpleNamespace(amounts=g['amounts']))
 part=r(34,42)+r(67,72)+r(79,87).replace(' elif kind',' if kind')+r(111,123).replace(';bad=[i for i,y in r.badpar(t) if y==direction and a<=i<b]','')+r(158,158)
 exec(part,g);return g['evaluate']
parse=parser()

def probe(t,kind,d='(',lo=0,hi=None):
 end=len(t) if hi==None else hi
 got=parse(dict(kind=kind,lang='en',cc='',offset=lo,end=end,why='opened and never' if d=='(' else ''),t)
 assert all(a[0]=='bounded' for a in got['arguments'])
 return [tuple(a[1:]) for a in got['arguments']]

def probes(kind,x,y):
 r=[]
 def add(text,want,label,d='(',lo=0,hi=None):
  pairs=probe(text,kind,d,lo,hi);assert pairs==want,(pairs,want,text)
  f=any(flag(*p)for p in pairs);assert f==any(u==0 or v<u for u,v in want)
  r.append(dict(text=text,span=[lo,len(text) if hi==None else hi],why=d,expected=want,flag=f,label=label))
 if kind=='Punctuation':
  for d,e in ['()',')(']:
   for u,v,label in [(x,y,'source numbers'),(x,x,'tie'),(x,x-1,'surplus'),(x,x+1,'other side')]:
    add(d*(u-1)+e*(v-1),[(u,v)],label,d,0,1)
   add(' '+d*(x-1)+e*(y-1),[],'no local mark',d,0,1)
   add(d*(x-1)+'\n'+e*(x-1),[(x,1)],'tie across lines',d)
   add(e*(x-1)+d*(x-1),[(x,x)],'order invisible',d)
 else:
  z,m={28:(1900,2),29:(2000,2),30:(2000,4)}[y]
  for yr,mo,u,label in [(z,m,x,'source numbers'),(z,m,y,'last'),(z,m,y+1,'one past'),(1900,2,29,'common century'),(2000,2,29,'leap century'),(2000,1,31,'long')]:
   add(f'{yr}-{mo:02}-{u:02}',[(u,calendar.monthrange(yr,mo)[1])],label)
  for t in ['2000-02-00','2000-01-32','§2000-02-31']:
   add(t,[],'outside numeric day branch')
 assert r[0]['expected']==[(x,y)] and {t['flag'] for t in r if t['expected']}=={False,True}
 return r

def data():
 obs=[];links=defaultdict(list)
 pins={'dev':'efa6b71a22bf525643308907b4e4075f90143b84b6e8aaa592d0a1728afdea06','test':'5dc8752551e051fb2197d0097073dd16ef1e9c4165897877031e9e95091861d0'}
 for phase,h in pins.items():
  path=base/'bench'/(phase+'.jsonl');buf=path.read_bytes();assert H(buf)==h
  start=0
  for i,l in enumerate(buf.splitlines(True),1):
   d=json.loads(l);pos=start;start+=len(l)
   if not any(op=='bounded' for op,x,y in d['arguments']):continue
   kind=d['kind'];assert(kind,d['sub']) in [('Punctuation',None),('Numbers and dates','day')]
   args=[]
   for op,x,y in d['arguments']:
    assert op=='bounded';args.append((x,y))
   bit=any(flag(*p) for p in args);assert ('Lean' in d['mask'])==('Z3' in d['mask'])==bit
   for p in sorted(set(args)):
    flipped=any(flag(*q)^(q==p) for q in args)
    links[phase,p].append(dict(row=len(obs),sensitive=flipped!=bit))
   obs.append(dict(phase=phase,line=i,cc=d['cc'],kind=kind,start=pos,end=start,sha256=H(l),args=args,flag=bit))
 return obs,links
