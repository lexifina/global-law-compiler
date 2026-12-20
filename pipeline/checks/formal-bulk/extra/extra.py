"""V4 supplement. Positive controls in controls.py. No replacement of frozen broad recall estimates."""
import re,hashlib,unicodedata as U
from collections import defaultdict
ROM='i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi xvii xviii xix xx xxi xxii xxiii xxiv xxv xxvi xxvii xxviii xxix xxx'.split()
# Keep true line-start or delimited ordinal positions, not every occurrence of a number followed by a dash.
line=re.compile(r'(?m)(?:^|(?<=[;:。；：])|(?=[①-⑳❶-❿]))[ \t\xa0　]{0,20}(?:(?:§{1,2}|[Aa]rt\.?)\s{0,3}[0-9]{1,4}[a-z]?\.?[ \t\xa0]+)?(?:(?P<c>[①-⑳❶-❿])|(?P<br>[（(]?)(?P<n>\d{1,3}|[IVXivx]{1,6}|[a-zA-Z])(?P<end>[.)）][ \t]{0,3}[–—-]?|[ \t\xa0]{0,3}[-—–―])(?=[ \t\xa0　]|[^\W\d_]))')
restart=re.compile(r'(?i)\b(?:omitted|deleted|repealed|revoked|reserved|inserted|substituted|abrogé|supprimé|réservé|derogad[ao]|revogad[ao]|vetad[ao]|uchylon\w*|aufgehoben|vacant|blank|intentionally|amended|renumbered|paragraphs? (?:\(|[0-9]))')
look=re.compile(r'[①-⑳❶-❿–—―）]|§|(?<=[0-9IVXivx۰-۹])\s{0,3}-|;\s{0,3}\(')
def labels(s,c,t,F):
 groups=defaultdict(list)
 for m in line.finditer(t):
  if m['c']:
   a=m.start('c');v=int(U.numeric(m['c']));fam='circle' if m['c']<='⑳' else 'dark';z=m.end('c')
  else:
   x=m['n'];a=m.start('n');z=m.end('n');br=m['br'];end=m['end'].strip().replace(' ','');d=x.isdecimal()
   if br and not end.startswith((')','）')):continue
   if not br and end=='.' and not t[z+1:z+2].isspace():continue
   if not br and end==')' and ';' not in t:continue
   style='N' if d else 'L' if x.islower() else 'U'
   if d:v=int(x)
   elif x.lower() in ROM and end[-1] in '–—-―':v=1+ROM.index(x.lower());style='R'+style
   elif len(x)==1:v=ord(x.lower())-96
   else:continue
   if not 1<=v<=500:continue
   fam=style+br+end
  groups[fam].append((a,z,v))
 for fam,g in groups.items():
  if not 2<=len(g)<=250:continue
  aa,zz,ns=map(list,zip(*g));ds=[b-a for a,b in zip(ns,ns[1:])];ok=ds.count(1)
  if not ok or ok<len(ds)-1 or ns[0]!=1:continue
  if fam in ('N()','L()','U()','N.','L.','U.') and all(not t[t.rfind('\n',0,a)+1:a].strip().strip('(') for a in aa):continue
  if min(b-a for a,b in zip(aa,aa[1:]))<(2 if fam in ('circle','dark') else 4):continue
  s.feature('list',c);F.append(['L',fam,aa,ns]);s.fcts['labels']+=len(ns)
  for j,d in enumerate(ds,1):
   if d!=1 and (len(ns)<6 or j==1 or j==len(ds) or d not in (0,2) or fam.startswith(('L','U')) or restart.search(t) or min(aa[j]-aa[j-1],aa[j+1]-aa[j])<10):s.skip['scope']+=1;continue
   s.q('suffix',c,aa[j-1],zz[j],[1,ns[j-1],ns[j]],d!=1,'ordinal steps',8,[fam,aa[j-1:j+1]])
# Only explicit matching measurement classes, displayed integer limits and one coordination.
# Do not translate cross-unit or exclusive endpoints, changes of rule, or alternatives into conflicts.
DUR={
 'day':'days day jours jour días día dias dia dagen dagen tage tagen giorni giorno дни дней',
 'hour':'hours hour heures heure horas hora ore stunden godzin',
 'month':'months month mois meses mes monate monaten mesi',
 'year':'years year ans an años año anos ano jahre jahren années anni lat',
 'week':'weeks week semaines semaine semanas wochen',
}
units={w:k for k,v in DUR.items() for w in v.split()};units.update({w:w for w in '% kg mg km mm cm m m² m³ ha eur'.split()})
lo=r'(?:at least|not less than|no less than|au moins|al menos|no menos de|pelo menos|mindestens|co najmniej|minimo|mínimo de|não inferior a|non inferiore a|не менее)'
hi=r'(?:at most|not more than|no more than|not exceeding|au plus|pas plus de|como máximo|no más de|a lo sumo|no máximo|não superior a|höchstens|nicht mehr als|nie więcej niż|non superiore a|не более)'
U1='(?:'+'|'.join(sorted(units,key=len,reverse=True))+r')(?!\w)'
stat=re.compile(r'(?i)(?<!\w)(?:(?P<lo>'+lo+')|(?P<hi>'+hi+r'))[ \t\xa0]{1,5}([0-9]{1,9})(?![0-9]|[.,]\d)(?:[ \t\xa0]{0,3}('+U1+r'))?(?!\w)')
andbut=re.compile(r'(?i)[\s,]{1,6}(?:and|but|et|mais|y|pero|e|mas|und|aber|i|ale|ma|и|но)\s{1,4}')
intro=re.compile(r'(?i)(?<!\w)(?:within|no later than|before the expiry of|not later than|dans un délai de|dans les|au plus tard|en el plazo de|dentro de|no prazo de|innerhalb von|w terminie|в течение|entro)[ \t\xa0]{1,5}([0-9]{1,6})\s{0,3}(?:working |business |calendar )?('+U1+r')')
def bounds(s,c,t,F):
 prev=None
 for m in stat.finditer(t):
  unit=units.get(m[4].lower()) if m[4] else None;side=1 if m[1] else -1;n=int(m[3]);a=m.start();b=m.end()
  F.append(['V',a,b,m.start(3),side,n,unit]);s.feature('range',c)
  if prev:
   p,v,k,d=prev
   if side!=d and unit and k in (None,unit) and a-p.end()<=20 and andbut.fullmatch(t[p.end():a]):
    left,right=(n,v) if side>0 else (v,n);name='window' if unit in DUR else 'bound';s.feature('paired',c)
    s.q(name,c,p.start(),b,[7,left,right],left>right,'coordinated closed bounds',8,[p.start(3),m.start(3),d,unit]);F.append(['J',p.start(),b,left,right,unit])
  prev=m,n,unit,side
 for m in intro.finditer(t):
  if units.get(m[2].lower()) in DUR:F.append(['T',*m.span(),m.start(1),int(m[1]),units[m[2].lower()]]);s.feature('deadline',c)
# Enumerated heads. Only explicit direct markers. Individual-level terms not retained verbatim.
head=re.compile(r'''(?i)(?:^|[\n;:。]|\b(?:the term|le terme|el término|o termo|il termine|der begriff|под))\s{0,5}(?:(?:\([a-z0-9]{1,4}\)|\d{1,3}[.)])\s{0,5})?["“«‘„「『]([^"“”’«»‘「」『』\r\n;:]{2,68})["”»’“」』]\s{0,4}(?:means|shall mean|is defined as|désigne|signifie|s'entend|significa|se entiende|entende-se|designa|bedeutet|bezeichnet|oznacza|означает|si intende|betekent)\b''')
quick=re.compile(r'["“«‘„「『]');qty=re.compile(r'[0-9]')
def aliases(s,c,t,F):
 seen=set();xs=[]
 for m in head.finditer(t):
  word=' '.join(U.normalize('NFC',m[1]).casefold().split())
  if len(word)<2 or not word[0].isalpha():continue
  key=hashlib.blake2b(word.encode(),digest_size=12).hexdigest();F.append(['D',*m.span(1),key]);s.feature('definition',c);xs.append((m.span(1),key));seen.add(key)
 if 2<=len(xs)<=150:
  keys=[int(k,16) for _,k in xs];s.q('alias',c,xs[0][0][0],xs[-1][0][1],[4,*keys],len(xs)!=len(seen),'same provision literal head',8,[a for a,k in xs]);s.feature('heads',c)

import ctypes as ct
pre=ct.CDLL(str(__import__('pathlib').Path(__file__).with_name('pre.so').resolve()))
pre.fast.argtypes=pre.seed.argtypes=(ct.c_char_p,ct.c_int)
pre.seed.restype=None
seeds=set()
for expr in (lo,hi,intro.pattern.split('(?:',1)[1].split(')',1)[0]):
 for w in expr.removeprefix('(?:').removesuffix(')').split('|'):
  assert w.islower(),w
  seeds.add(w.encode()[-2:])
raw=b''.join(sorted(seeds));pre.seed(raw,len(raw))
def scan(s,c,t,F):
 if len(t)>60000:s.skip['long']+=1;return
 x=t.encode();mask=pre.fast(x,len(x))
 if mask&1 and ('\n' in t or ';' in t or '；' in t or '。' in t or '①' in t or '❶' in t or ':' in t or '：' in t):
  s.gates['fbsuffix']+=1;labels(s,c,t,F)
 if mask&2 and quick.search(t):s.gates['fbalias']+=1;aliases(s,c,t,F)
 if mask&4:s.gates['fbbound']+=1;s.gates['fbwindow']+=1;bounds(s,c,t,F)
