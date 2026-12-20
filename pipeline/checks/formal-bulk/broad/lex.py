from kit import engine as E
from collections import defaultdict
from functools import lru_cache
import re,scripts,sibling
from graph import token
bullet=re.compile(r'(?m)^\s{0,8}[-*–—•▪●·○‒◆]\s')
inline=re.compile(r'(?<!\w)(?:\((?:[a-zA-Z]|\d{1,3}|[ivx]{2,5})\)|[a-zA-Z0-9]\))(?=\s)')
mark=re.compile(r'[)）\]、.．:፡]')
reset=re.compile(r'(?i)\b(?:omitted|deleted|repealed|revoked|reserved|inserted|substituted|abrogé|supprimé|réservé|derogad[ao]|revogad[ao]|uchylon\w*|aufgehoben|vacant|blank|intentionally|amended|renumbered|paragraphs? (?:\(|[0-9]))')
quotes=re.compile(r'''["“«‘„「『]([^"“”’«»‘「」『』\r\n]{1,100})["”»’“」』]''')
units=re.compile(r'(?i)\s*(kg|mm|km|ha|cm|m²|m³|km/h|m|l|kwh|mg|kw|kg/m²|°C)\b')
number=re.compile(r'\d+(?:[.,]\d+){0,4}')
head=re.compile(r'(?i)(?:^|\n)\s*(?:[a-z0-9]{1,3}[.)]\s*)?["“«]?([a-zÀ-ž][^:—\n;]{1,45}?)["”»]?\s*(?:—|–|:\s+)(?=\w)')
cue=re.compile(r'(?i)\b(?:definitions?|interpretation|définitions?|definições|definiciones|begriffsbestimmungen|definicje|определения|під терміном|definizioni|means that|understood to mean|for the purposes of this|in this (?:act|section|chapter|regulation)|w rozumieniu|należy rozumieć)\b')
clock=re.compile(r'(?i)\b(?:within|not later than|no later than|délai|dans les|avant le|au plus tard|w terminie|terminie|dentro de|plazo|prazo|entro|spätestens|innerhalb|término|deadline|period of|expires?|lapse of|entry into force|days? (?:from|after|before|of)|w ciągu|au terme|срок|течение)\b')
counts=re.compile(r'(?i)\b(?:and|or|to|bis|hasta|à|do|a|au|até|et|y|through)\b')
start=re.compile(r'(?i)\b(?:between|from|entre|de|od|desde|du|da|von|fra)\s*$')
# Relationship between two ends of a cell, or two displayed thresholds. No invented endpoints.
def lists(s,c,t,F):
 if len(t)>60000:return
 if '\n' not in t and t.count(')')<2:return
 s.gates['fbchain']+=1
 try:items=scripts.parse(t,c[2])
 except (IndexError,ValueError,KeyError):s.skip['script_error']+=1;items=[]
 gs=sibling.flat(items);seen={i.a for i in items}
 if t.count(')')>=2:
  more=defaultdict(list)
  for m in inline.finditer(t):
   x=m[0].strip('()');a=m.end()-1-len(x)
   if a in seen or len(x)>1 and not x.isdecimal():continue
   n=int(x) if x.isdecimal() else ord(x.lower())-96
   if not 1<=n<=300:continue
   key=('n' if x.isdecimal() else 'a' if x.islower() else 'A')+('()' if '(' in m[0] else ')')
   more[key].append(sibling.Item(0,a,a+len(x),n,key,0,x,'inline'))
  for k,g in more.items():
   if g[0].n==1 and len(g)>1 and any(y.n==x.n+1 for x,y in zip(g,g[1:])):gs.append(g)
 if len(bs:=[m.start() for m in bullet.finditer(t)])>=2:F.append(['B',bs]);s.feature('list',c)
 for g in gs:
  if len(g)<2:continue
  style=g[0].style;ns=[x.n for x in g];starts=[x.a for x in g];ds=[y-x for x,y in zip(ns,ns[1:])];ok=ds.count(1)
  if not ok and (len(ns)<3 or ns[0]!=1):continue
  if ok*3<len(ds) and len(ds)>2:continue
  if not mark.search(style) and ok<2:continue
  F.append(['L',style,starts,ns]);s.feature('list',c);s.fcts['label']+=len(ns)
  exclude=len(ns)>100 or any(d<0 or d>3 for d in ds) or len(set(x.depth for x in g))>1
  for j,d in enumerate(ds,1):
   x,y=g[j-1:j+1];bad=d==0 or d>1
   if d<0:s.skip['restart']+=1;continue
   if bad:
    s.fcts['delta']+=1;ev,mirror=sibling.evidence(g,j)
    if exclude or mirror or ev!=2 or ok!=len(ds)-1 or ns[0]!=1 or len(ns)<5 or not mark.search(style) or reset.search(t[max(0,x.a-150):y.a+150]) or x.text==y.text or min(len(x.text),len(y.text))<7 or len(x.text)>2500 or len(y.text)>2500 or style.startswith('l:') and x.n in (8,9,13,14,20,21,22,23,24):s.skip['structure']+=1;continue
   s.q('chain',c,x.a,y.b,[1,x.n,y.n],bad,'adjacent labels',7+int(len(ns)>6)+int('(' in style),[style,starts,ns,j] if len(ns)<=100 else [style,[x.a,y.a],[x.n,y.n],1])

def markers(s,c,t,F,p):
 for m in p.role.finditer(t):F.append(['O',*m.span(),m.lastgroup,token(E.FOLD(t[max(0,m.start()-60):m.start()])),token(E.FOLD(t[m.end():m.end()+70]))])
 defs=[m.span() for m in p.markers['definition'].finditer(t)]
 if cm:=cue.search(t):
  F.append(['H',*cm.span()]);s.feature('definition',c)
  for m in head.finditer(t):F.append(['D',*m.span(1),token(E.FOLD(m[1])),'heading'])
 for a,b in defs:F.append(['M',a,b]);s.feature('definition',c)
 if any(x in t for x in '"“«‘„「『'):
  for m in quotes.finditer(t):
   a,b=m.span(1);kind='D' if any(0<i-b<12 and not t[b+1:i].strip(' \u00a0,\t:—–-') or 0<a-j<5 for i,j in defs) else 'U'
   F.append([kind,a,b,token(E.FOLD(m[1])),'quote'])
   if kind=='D':s.feature('definition',c)
 if m:=clock.search(t):F.append(['K',*m.span()]);s.feature('deadline',c)
 # Preserve lexical support even where the engine has no usable target ID.
 for name,pat in [('ref',p.ref),('self',p.selfref),('act',p.act)]:
  for m in pat.finditer(t):
   if m.start()<=1 or not m[0]:continue
   F.append(['R',*m.span(),name]);s.feature('ref',c)
wdgate=re.compile(r'\d{4}')
@lru_cache(80)
def duration(l):
 p=E.pack(l);return E.rx((E.L if l not in E.CJK else '')+E.named(p.d,E.TIME)+(E.R if l not in E.CJK else ''))
def values(s,c,t,F,p):
 last=None;cell=None
 for m in number.finditer(t):
  if len(m[0])>24:last=None;continue
  a,b=m.span();base=max(0,a-50);end=min(len(t),b+48);u=p.unit.match(t,b,end) or units.match(t,b,end);y=u.end() if u else b
  unit=(u.lastgroup or u[0].strip().lower()) if u else None
  if unit=='symbol':unit='percent' if u[0].strip() in ('%','٪') else u[0].strip()
  pre=p.pre.search(t[base:a]);post=p.post.match(t,y,min(y+25,len(t))) if p.post else None
  op=pre.lastgroup if pre else post.lastgroup if post else None
  if op=='sym':op=pre['sym']
  if op in ('from','to') and unit not in E.TIME:op=None
  lo=base+pre.start() if pre else a
  z=(int(m[0]) if m[0].isdecimal() else E.decimal(m[0],m[0])[0]);hi=post.end() if post else y
  paired=False
  if last and 0<a-last[2]<28:
   l,h,e,v,k=last;gap=t[e:a].strip();strong=bool(gap and p.fromto.fullmatch(gap));opening=bool(start.search(t[max(0,l-16):l]));dash=gap in ('-','–','—','~','…')
   if (strong or dash or opening and counts.fullmatch(gap)) and (not k or not unit or k==unit):
    if not (re.search(r'\d[./-]$',t[max(0,l-3):l]) or re.match(r'[./-]\d',t[b:b+2])):
     paired=True;F.append(['I',l,y,v,z,k or unit,a,strong,opening]);s.feature('range',c)
     if (strong or opening or k or unit or dash and len(t[e:a])>1) and isinstance(v,int) and isinstance(z,int) and v<10**12 and z<10**12:
      if v<=z or (unit and strong and opening):s.q('order',c,l,y,[7,v,z],v>z,'ordered ends',8,[h,a,b,k or unit])
      else:s.skip['range_direction']+=1
      if cell and cell[5]==(k or unit) and '\n' in t[cell[1]:l] and 0<=l-cell[1]<160 and isinstance(v,int) and cell[2]<v and cell[3]<z and cell[2]<=cell[3] and v<=z:
       left,stop,r,w,st,_=cell
       if w+1==v or k and unit and strong and opening and t[stop:l].count('\n')==1:
        s.q('grid',c,left,y,[2,r,w,v,z],w+1!=v,'integer cells',6,[st,stop,l,a,k or unit])
       else:s.skip['grid_scope']+=1
      cell=(l,y,v,z,a,k or unit)
  if unit or op:
   F.append(['V',lo,hi,a,b,z,unit,op]);s.feature('quantity',c)
   if op and op not in ('from','to'):s.feature('range',c)
   if unit in E.TIME:
    s.feature('deadline',c)
    if op or p.trigger.match(t,y,min(len(t),y+50)) or p.lefttrigger.search(t[base:a]):F.append(['T',lo,hi,a,z,unit,op])
  last=None if paired else (a,b,y,z,unit)
 # Also find spelled clocks, including clocks with a qualifying adjective.
 for m in duration(p.code).finditer(t):
  before=t[max(0,m.start()-42):m.start()].rstrip();words=before.split()
  if not words:continue
  i=E.FOLD(words[-1]);v=p.word.get(i)
  if v is not None or p.pre.search(before) or p.trigger.match(t,m.end(),min(m.end()+44,len(t))):
   F.append(['W',*m.span(),m.lastgroup,v]);s.feature('deadline',c)
 if wdgate.search(t):
  for pat in p.dates:
   for m in pat.finditer(t):
    mo=p.month.get(E.FOLD(m['m']))
    if mo is not None:F.append(['A',*m.span(),int(m['year']),mo,int(m['day'])]);s.feature('date',c)
  for m in p.weekday.finditer(t):F.append(['Y',*m.span(),p.wd.get(E.FOLD(m[0]))])

def lex(s,c,t,F):
 p=E.pack(E.loadcode(c[2]));lists(s,c,t,F)
 if len(t)>60000:s.skip['lex_length']+=1;return
 markers(s,c,t,F,p);values(s,c,t,F,p)
