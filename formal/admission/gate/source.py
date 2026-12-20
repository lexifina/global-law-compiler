"""Second reading of a deliberately narrow, certified slice. No production parser, locale or calendar imports."""
import re,json,hashlib,pathlib
P=pathlib.Path
HERE=P(__file__).resolve().parent
REG=HERE.parent/'register'
H=lambda data:hashlib.sha256(data).hexdigest()
rows=lambda name: map(json.loads,(REG/name).open())
anchors={a['id']:a for a in rows('anchors.jsonl')}
anchors.update({a["id"]:a for a in rows("control.jsonl")if a["id"] in (201,206,207,209)})
# Scope is deliberately a printed *fragment*, not agreement with any external event.
groups={'band':[2,4,11,15,20,23,25,36,42,43,51,66,94,101,117,121,123,125,201,209],
 'cal':[0,8,30,33,54,57,64,65,72,75,84,87,90,93,96,113,122,130,206,207],
 'week':[14,16,29,41,49,52,73,77,80,81,88,98,99,100,133]}
keys={i:k for k,v in groups.items()for i in v}
def get(i):
 a=anchors[i]; data=P(a['path']).read_bytes();raw=data[a['start']:a['end']]
 if H(data)!=a['sha'] or H(raw)!=a['span']: raise ValueError('bytes')
 return raw.decode().replace('\r\n','\n')
# local attested lexemes only
months='january januari|february février lutego helmikuuta|mars آذار|april abril kwietnia نيسان|may|june juin حزيران|july juillet جويلية|august|september septembre|october octobre|november listopada نوفمبر|december décembre dezembro'
days='monday poniedziałek|tuesday|wednesday الأربعاء|thursday الخميس|friday vendredi|saturday samedi|sunday'
def lex(s):return {w:n for n,ws in enumerate(s.split('|')) for w in ws.split()}
M=lex(months);D=lex(days)
band=re.compile(r'^\s*\|?\s*([0-9]+)\s*(?:-|–|to|à|a)\s*([0-9]+)(?![\d.,]\d)')
def parse(t,k):
 if k=='band':
  rows=[line for line in t.splitlines() if line.strip()]
  if len(rows)!=2:raise ValueError('not two adjacent lines')
  ab=[band.match(r) for r in rows]
  if not all(ab):raise ValueError('not two integer ranges')
  v=[int(x)for m in ab for x in m.groups()];a,b,c,d=v
  if not(a<b and c<d and a<c):raise ValueError('outside domain')
  return [2]+v
 if k=='cal' and re.fullmatch(r'\d{4}-\d\d-\d\d',t):y,m,d=map(int,t.split('-'));w=[]
 else:
  parts=[s for s in re.sub(r'(?<=\d)(st|nd|rd|th)\b','',t.lower()).replace(',',' ').split() if s!='de']
  w=[D[parts.pop(0)]] if k=='week' else []
  x,z,yr=parts
  if x in M:x,z=z,x
  y,m,d=int(yr),M[z]+1,int(x)
 if not(1600<=y<=2199 and 1<=m<=12 and 1<=d<=32):raise ValueError('date bounds')
 return [11 if w else 5,y,m,d]+w

def length(y,m):return [31,28+int(y%4==0 and (y%100!=0 or y%400==0)),31,30,31,30,31,31,30,31,30,31][m-1]
def dow(y,m,d): # March-based numbering
 if m<=2:y-=1;m+=12
 return (d+13*(m+1)//5+y+y//4-y//100+y//400-2)%7

def decide(op):
 tag,a,b,c,*e=op
 if tag==2:return b+1!=c
 if tag==5:return c>length(a,b)
 if tag==11 and c<=length(a,b):return e[0]!=dow(a,b,c)
 raise ValueError('outside domain')

def changes(i,t):
 # 20 distinct one-token replacements per anchor, including controls.
 k=keys[i]; op=parse(t,k); _,a,b,c,*e=op
 if k=='band':
  off=t.index('\n')+1;match=band.match(t[off:]);s,u=match.span(1);s+=off;u+=off
  # two edge slots; wider outer-end edits must not change join
  yield t[:s]+str(b+1 if c!=b+1 else b)+t[u:]
  if c>b+1:
   # Existing break: touching either neighbouring join loses the production row.
   # Preserve the gap by editing the value in the next column on this row.
   s,u=list(re.finditer(r'\d+',t[off:]))[2].span();s+=off;u+=off
   for j in range(1,20):yield t[:s]+str(int(t[s:u])+j)+t[u:]
   return
  s,u=match.span(2);s+=off;u+=off
  for j in range(1,20):yield t[:s]+str(e[0]+j)+t[u:]
 else:
  # change day for calendar, year for weekday
  slots=list(re.finditer(r'\d+',t));n=slots[0] if k=='week' and len(slots[0][0])==4 else slots[-1] if k=='week' or len(slots[0][0])==4 else slots[0]
  if k=='week': vals=[y for y in range(a-28,a+28) if y!=a and c<=length(y,b)][:20]
  else:vals=[v for v in [length(a,b)+1]+list(range(1,24)) if v!=c][:20]
  if k=="cal" and decide(op):
   year=next(x for x in slots if len(x[0])==4); stable=next(y for y in range(a-1,a-12,-1) if c>length(y,b)); yield t[:year.start()]+str(stable)+t[year.end():];vals=vals[:19]
  for v in vals:yield t[:n.start()]+str(v).zfill(len(n[0]))+t[n.end():]
