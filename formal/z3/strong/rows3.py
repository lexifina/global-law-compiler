"""Strong/1.1 selective extensions. Integer population schedules, whole-day calendars.
No claim of totality/exclusivity or of composability of different lists without review.
"""
import re,collections,datetime
from probes import L,R,norm,I
N=r'[0-9]{1,3}(?:[., \u00a0\u202f][0-9]{3}){1,3}|[0-9]{1,10}'
# Denominators of countable units only, not duration, mass or money.
axis=r'employees|workers|members|persons|inhabitants|voters|residents|staff|pupils|students|customers|subscribers|seats|participants|electors|dwellings|inhabitants|habitants|personnes|salariés|travailleurs|électeurs|employés|agents|adhérents|élèves|membres|logements|places|sièges|lits|unités|enfants|emplois|habitantes|trabajadores|trabajador[ae]s|empleados|electores|alumnos|personas|miembros|viviendas|plazas|assalariats|treballadors|empregados|trabalhadores|eleitores|pessoas|membros|alunos|vereadores|servidores|abitanti|dipendenti|lavoratori|elettori|persone|membri|alunni|Einwohner[n]?|Mitglieder[n]?|Arbeitnehmer[n]?|Beschäftigte[n]?|inwoners|leden|werknemers|personen|mieszkańców|pracowników|osób|członków|человек[а]?|граждан|жителей|работников|locuitori|persoane|membri|invånare|personer|elever|asukasta|henkilöä'
axis='(?:'+axis+')'
lt=r'fewer than|less than|under|moins de|menos de|inferior a|menys de|meno di|unter|weniger als|mniej niż|poniżej|менее|меньше|minder dan|sub|färre än|under'
lte=r'up to(?: and including)?|no more than|not more than|not exceeding|at most|jusqu[’\']à|au plus|hasta|como máximo|até|fino a|bis(?: zu)?|do|до|ten hoogste|tot en met|până la|högst'
gt=r'more than|over|above|plus de|au-delà de|supérieur à|más de|més de|mais de|superior a|oltre|più di|mehr als|über|powyżej|ponad|свыше|более|meer dan|peste|över|fler än'
gte=r'at least|not less than|au moins|à partir de|al menos|pelo menos|almeno|mindestens|ab|co najmniej|не менее|ten minste|minst'
inc=r'(?:[–—−-]|to|through|à|a|até|bis(?: zu)?|до|do|till|tot en met|la|and|et|y|e|i|und)'
head=r'(?<![\w.,])(?:(?P<lt>'+lt+r')\s+|(?P<le>'+lte+r')\s+|(?P<gt>'+gt+r')\s+|(?P<ge>'+gte+r')\s+|(?P<from>from|between|entre|de|da|del|van|von|od|от|с|från)\s+)?'
row=re.compile(head+r'(?P<n>'+N+r')\s*(?:(?P<sep>'+inc+r')\s*(?P<b>'+N+r')\s*)?(?P<unit>'+axis+r')\b(?:\s+(?P<tail>or more|or fewer|and over|or less|and above|et plus|et moins|ou plus|ou moins|y más|o más|o menos|ou mais|ou menos|e mais|und mehr|en meer|en minder|i więcej|и более|и менее)\b)?',I)
closed=re.compile(r'^(?:or fewer|or less|et moins|ou moins|o menos|ou menos|en minder|и менее)$',I)
negate=re.compile(r'\b(?:not|no|ne|não|non|pas|niet|nicht|nie|не|at|de la|dont|minimum de|au moins de)\s+$',I)
qual=re.compile(r'\b(?:except|unless|excluding|sauf|à l.exception|excepto|exceto|toutefois|excluding|não se aplica|salvo|aber|除外)\b',I)
cue=re.compile(r'\b'+axis+r'\b',I)
num=lambda x:int(re.sub(r'\D','',x))
def scan(t):
 if len(t)>42000 or not re.search('[0-9]',t) or not cue.search(t):return
 for m in row.finditer(t):
  if negate.search(t[max(0,m.start()-26):m.start()]):continue
  if m['tail'] and (m['b'] or m['lt'] or m['le'] or m['gt'] or m['ge']):continue
  a=num(m['n']);b=num(m['b']) if m['b'] else None
  if b is not None:
   if m['lt'] or m['le'] or m['gt'] or m['ge'] or (norm(m['sep']) in ('and','et','y','e','i','und') and norm(m['from'] or '') not in ('between','entre')):continue
  elif m['lt'] or m['le'] or (m['tail'] and closed.match(m['tail'])):a,b=0,a-int(bool(m['lt']))
  elif m['gt'] or m['ge'] or m['tail']:a+=int(bool(m['gt']))
  else:continue
  if b is not None and b<a:continue
  yield norm(m['unit']),a,b,m.span()
# Keep contiguous lists together. A second sequence is not a continuation; clipped outer range not a question.
def grouped(t,key):
 seq=[]
 def emit(rows):
  if len(rows)<2:return
  left,right=rows[0],rows[-1]
  if len(rows)==2 and not (left[1]==0 or right[2] is None):return
  if len(rows)>44 or qual.search(t[left[3][0]:right[3][1]]):return
  yield 'B','bands',dict(bands=[[a,b] for _,a,b,_ in rows],lo=left[1],hi=right[2]),[(key,'band',i,j) for _,a,b,(i,j) in rows]
 for unit,a,b,span in scan(t):
  if seq:
   u,c,d,s=seq[-1];gap=t[s[1]:span[0]]
   if not (d is not None and u==unit and a>c and (b is None or b>d) and abs(a-d)<=max(2,d//50) and len(gap)<350 and re.search('[;\n:|•]| [a-z0-9][.)] |[0-9]° |[ —–-]{3}',gap)):
    yield from emit(seq);seq=[]
  seq.append((unit,a,b,span))
 yield from emit(seq)
months={
'en':'January February March April May June July August September October November December',
'fr':'janvier février mars avril mai juin juillet août septembre octobre novembre décembre',
'pt':'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro',
'es':'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre',
'it':'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre',
'de':'Januar Februar März April Mai Juni Juli August September Oktober November Dezember',
'nl':'januari februari maart april mei juni juli augustus september oktober november december',
'ru':'января февраля марта апреля мая июня июля августа сентября октября ноября декабря',
'uk':'січня лютого березня квітня травня червня липня серпня вересня жовтня листопада грудня',
'pl':'stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia',
'ro':'ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie',
'sv':'januari februari mars april maj juni juli augusti september oktober november december',
}
# Only full dates on both sides (no inferred carry across years).
conn=r'\b(?:from(?: the)?|du|de|del|desde(?: el)?|dal|da|vom|von|od(?: dnia)?|с|з|van|fra|från(?: och med)?)\s+'
to=r'\s+(?:(?:г\.|года|roku|r\.|року)\s+)?(?:to|through|until|au|a|al|até|bis(?: zum)?|do(?: dnia)?|по|до|tot(?: en met)?|til|till(?: och med)?)\s+(?:(?:el|le|o|the)\s+)?'
dmy=r'(\d{1,2})(?:er|st|nd|rd|th|\.|º|°)?\s+(?:(?:day of|of|de)\s+)?([a-zа-яіїєéûäç]+)\s+(?:de\s+)?(1[6-9]\d\d|20\d\d|21\d\d)'
mdy=r'([a-z]+)\s+(\d{1,2})(?:st|nd|rd|th)?[,]?\s+(1[6-9]\d\d|20\d\d|21\d\d)'
windows=re.compile(conn+dmy+to+dmy+r'\b',I);usa=re.compile(conn+mdy+to+mdy+r'\b',I)
years=re.compile(r'\b(?:1[6-9]|2[01])[0-9]{2}\b')
def dates(t,key,L):
 if L not in months or len(list(years.finditer(t)))<2:return
 mns=months[L].casefold().split()
 def cv(d,m,y):return datetime.date(int(y),mns.index(m.casefold())+1,int(d)).isoformat()
 for r in ([windows,usa] if L=='en' else [windows]):
  for m in r.finditer(t):
   try:
    d,e=(1,2) if r==windows else (2,1);a=cv(m[d],m[e],m[3]);b=cv(m[d+3],m[e+3],m[6])
   except ValueError:continue
   yield 'C','window',dict(start=a,end=b),[(key,'period',*m.span())]
def compile_act(items,lang):
 for key,l,t in items:
  if not t or len(t)>42000 or not re.search(r'[0-9]',t) or L.amend.search(t):continue
  if any(x.isdigit() for x in t):
   yield from dates(t,key,lang)
   yield from grouped(t,key)
   if lang=='en' and ' and ' in t:
    for m in R.limit.finditer(t):
     z=cue.match(t,m.end()+1)
     if not z or not t[m.end()].isspace():continue
     a=int(m[2])+(norm(m[1])=='more than');b=int(m[4])-(norm(m[3])=='less than')
     yield 'B','bounds',dict(lower=a,upper=b),[(key,'band',m.start(),z.end())]
