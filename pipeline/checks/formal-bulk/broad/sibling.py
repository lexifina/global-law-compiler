import re,json,sys,math,random,os,itertools
from collections import defaultdict,Counter
from dataclasses import dataclass
from pathlib import Path
BASE=Path(__file__).resolve().parent
METHODS='script tree reading formal world'.split()
# Strict boundary. A leading article number sometimes introduces the first paragraph.
rx=re.compile(r'(?m)^([ \t\u00a0]*)(?:(?:#+\s*)?\d{1,4}\.?[ \t]+(?=\())?(\(?)(\d{1,3}|[a-zA-Zα-ωа-я]|[ivxIVX]{2,6})([.)º°]|[ \t][—–-])(?=\s|$|[A-Z“«])')
rom='i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii xix xx'.split()
@dataclass
class Item:
 i:int;a:int;b:int;n:int;style:str;depth:int;token:str;text:str=''

def parse(t):
 out=[]
 for m in rx.finditer(t):
  pad,br,x,end=m.groups();d=x.isdecimal();typ='n' if d else ('U' if x.isupper() else 'l');y=x.lower()
  if br and end!=')' or not d and len(y)>1 and y not in rom:continue
  n=int(x) if d else ord(y)-ord('α' if 'α'<=y<='ω' else 'а' if 'а'<=y<='я' else 'a')+1 if len(y)==1 else 0
  if not d and y in rom and (len(y)>1 or y=='i' and (not out or out[-1].token.lower() not in ['g','h','j']) or out and out[-1].style.startswith('r'+typ)):
   typ='r'+typ;n=rom.index(y)+1
  if not 0<n<=300:continue
  if out:out[-1].text=t[last:m.start()].strip()
  out.append(Item(len(out),m.start(3),m.end(3),n,typ+br+end,len(pad.expandtabs()),x));last=m.end()
 if out:out[-1].text=t[last:].strip()
 return out

def flat(items):
 groups=defaultdict(list)
 for i in items:groups[i.style].append(i)
 return list(groups.values())

def edges(groups):
 for g in groups:
  for j in range(1,len(g)):
   x,y=g[j-1:j+1];delta=y.n-x.n
   if x.token==y.token or 2<=delta<=3:yield g,j,x,y,delta

def evidence(g,j):
 a,b=g[j-1:j+1];d=b.n-a.n
 left=j>=2 and g[j-2].n==a.n-1
 right=j+1<len(g) and g[j+1].n in {b.n+1,b.n+2 if not d else b.n+1}
 mirror=not d and j+1<len(g) and g[j+1].n==b.n+2
 return int(left)+int(right),mirror

def best(alarms):return max(alarms,key=lambda a:(a[0],-a[2].a),default=None)
def engine(method):
 import importlib.util as util
 spec=util.spec_from_file_location('impl_'+method,BASE/method/'run.py');m=util.module_from_spec(spec);spec.loader.exec_module(m);return m.detect

def packet(p,m,det):
 t=p['text'];doc=p['doc'];r=det(parse(t),t,doc)
 if not r:return
 s,x,y=r;dup=x.token==y.token
 claim=(f'The line label {y.token} repeats after {x.token} in the same label format; check that both lines share a parent.' if dup else f'The label after {x.token} is {y.token}; check the intervening slot for reservation or removal.')
 a=len(t[:y.a].encode());end=a+len(y.token.encode())
 return dict(wave=7,method=m,doc=dict(doc,start=a,end=end),second=p['second'],claim=claim,kind='duplicate' if dup else 'jump',confidence=round(min(.99,max(.1,s/100)),3))

def cli(m):
 if len(sys.argv)==2 and sys.argv[1]=='test':
  f=engine(m)
  for t,want in [('(1) File.\n(2) Serve.\n(3) Pay.',False),('1) alpha;\n1) beta;\n3) gamma.',True),('(a) supply;\n(b) keep;\n(b) send;\n(d) list.',True),('1. Safe.\n2. Check.\n3. Last.',False)]:
   r=f(parse(t),t,dict(cc='gb',lang='en'));assert bool(r)==want,(m,t,r)
   if r:assert r[2].a==t.rindex(r[2].token+')')
  print(m,'OK');return
 from cases import packets
 engine_cached=engine(m)
 for p in packets(7,*sys.argv[1:]):
  pred=packet(p,m,engine_cached)
  if pred:print(json.dumps(pred,ensure_ascii=False))
