"""Narrow count-of-time grammar. Equal units only. Do not infer a single event or translate months to days."""
import re,unicodedata as u
from logic import require
# Hours, days, months and years. Match whole forms only. Deliberately exclude bare undifferentiated date components.
lex='''en hour hours|day days|month months|year years
fr heure heures|jour jours|mois|an ans années année
de Stunde Stunden|Tag Tage Tagen|Monat Monate Monaten|Jahr Jahre Jahren
it ora ore|giorno giorni|mese mesi|anno anni
af uur|dag dae|maand maande|jaar
nl uur uren|dag dagen|maand maanden|jaar jaren
hi घंटा घंटे घंटों|दिन दिनों|मास मासों महीने माह महीनों|वर्ष वर्षों साल
ru часа часов|дней дня день|месяцев месяца месяц|лет год года
kk сағат сағаттан|күн күннен|ай айдан|жыл жылға жылға жылмен жылдық
sv timmar timme|dagar dag dagar|månader månad|år
fi tuntia tunnin|päivää päivän|kuukautta kuukauden|vuoden vuotta
mt sigħat siegħa|ġranet jum jiem|xahar xhur|sena snin
ga uair huaire uaire|lá láithí laethanta|mí mhí|bliain bliana bhliain mbliana
fil oras|araw|buwan|taon'''
U=('hour','day','month','year');W={l:{w.casefold():unit for unit,part in zip(U,p.split('|'),strict=True) for w in part.split()} for l,p in (s.split(' ',1) for s in lex.splitlines())}
# Different grammar A expands cardinals, B decodes the pieces by place value. Exact shared vocabulary; not independent of lexicon errors.
small={'en':'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen',
'fr':'zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf',
'de':'null eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn',
'it':'zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove',
'af':'nul een twee drie vier vyf ses sewe agt nege tien elf twaalf dertien veertien vyftien sestien sewentien agtien negentien',
'nl':'nul één twee drie vier vijf zes zeven acht negen tien elf twaalf dertien veertien vijftien zestien zeventien achttien negentien'}
tens={'en':'twenty thirty forty fifty sixty seventy eighty ninety','fr':'vingt trente quarante cinquante soixante','de':'zwanzig dreißig vierzig fünfzig sechzig siebzig achtzig neunzig','it':'venti trenta quaranta cinquanta sessanta settanta ottanta novanta','af':'twintig dertig veertig vyftig sestig sewentig tagtig negentig','nl':'twintig dertig veertig vijftig zestig zeventig tachtig negentig'}
S={l:[w.casefold() for w in z.split()] for l,z in small.items()};D={l:[w.casefold() for w in z.split()] for l,z in tens.items()}
A={l:{w:i for i,w in enumerate(S.get(l,[]))} for l in W}
for l,T in D.items():
 for n,w in enumerate(T,2):
  A[l][w]=n*10
  if l in ('en','fr'):
   for j,s in enumerate(S[l][1:10],1):A[l][w+(' et ' if l=='fr' and j==1 else '-')+s]=n*10+j
  if l=='de':
   for j,s in enumerate(S[l][1:10],1):A[l][('ein' if j==1 else s)+'und'+w]=n*10+j

# No internal number suffixes (twenty four, milliers), fractions, ranges, pieces of dates, typographic split, year label or thousands.
# NFKC is intentionally not used: it can merge source anchors across punctuation.
space=' \t\u00a0\u202f'
block=set('hundred thousand million billion cent cents mille million millions hundert tausend cento mila mille honderd duisend duizend'.split())
parts=set('half third quarter demi quart moitié halb halben mezzo mezzo media anderhalf half anderhalwe demi-'.split())
links=set('and et und e en'.split())

def ok(left,right,l):
 left=left.casefold().rstrip();right=right.casefold()
 if re.search(r'(?:\d\s*[.,]|[\d–—/−%+\-])$',left):return False
 pre=re.findall(r'[\w-]+',left[-80:]);stop=set(A[l])|block|parts
 if pre and pre[-1] in links and len(pre)>=2 and (pre[-2] in stop or pre[-2].isdecimal()):return False
 if pre and pre[-1] in stop and left.endswith(pre[-1]):return False
 return not re.match(r'\s+(?:(?:and|et|und|en|e)\s+)?(?:a |one |un |ein )?(?:half|demi|halb|quart|quarter|mezzo)\b',right)

def regex(s,l):
 require(l in W and len(s)<12000)
 z=s.casefold();offsets={0:0};p=0
 for i,c in enumerate(s,1):p+=len(c.casefold());offsets[p]=i
 alt=lambda a:'|'.join(sorted(map(re.escape,a),key=len,reverse=True)) or '(?!)'
 bound=r'[\w\u0900-\u0963\u0966-\u097f\u0300-\u036f]'
 rx=re.compile('(?<!'+bound+r')(\d{1,3}|'+alt(A[l])+r')[ \t\u00a0\u202f]+('+alt(W[l])+')(?!'+bound+')')
 out=[]
 for m in rx.finditer(z):
  start,end=m.span();x=m[1];val=int(x) if x.isdecimal() else A[l][x]
  if start in offsets and end in offsets and 1<=val<=999 and ok(z[:start],z[end:],l):out.append([W[l][m[2]],val,offsets[start],offsets[end]])
 return out

def value(tok,l):
 s=S.get(l,[]);d=D.get(l,[])
 if len(tok)==3:
  a,b,c=tok
  if l=='fr' and b=='et' and c=='un' and a in d:return (2+d.index(a))*10+1
  return
 if len(tok)!=1:return
 x=tok[0]
 if len(x)<=3 and x.isdecimal():return sum(u.decimal(c)*10**p for p,c in enumerate(x[::-1]))
 if x in s:return s.index(x)
 if x in d:return (d.index(x)+2)*10
 if '-' in x and x.count('-')==1 and l in {'en','fr'}:
  a,b=x.split('-');singles=s[1:10]
  if a in d and b in singles and (b!='un' or l=='en'):return 10*(2+d.index(a))+1+singles.index(b)
 if l=='de':
  for p,v in enumerate(d,2):
   if x.endswith('und'+v):
    front=x[:-3-len(v)];single=['ein']+s[2:10]
    if front in single:return p*10+1+single.index(front)

def tokenize(s):
 # Start from units. Hyphen is internal only between two alphabetic characters.
 tokens=[];a=None
 for i,c in enumerate(s+' '):
  word=c.isalnum() or c=='_' or u.category(c)[0]=='M' or (c=='-' and 0<i<len(s)-1 and s[i-1].isalpha() and s[i+1].isalpha())
  if word and a is None:a=i
  if not word and a is not None:tokens.append((s[a:i].casefold(),a,i));a=None
 return tokens

def spans(s,l):
 require(l in W and len(s)<12000);t=tokenize(s);out=[]
 for i,(unit,_,end) in enumerate(t):
  if unit not in W[l]:continue
  for j in (i-3,i-1):
   if j<0 or any(not s[b:x] or s[b:x].strip(space) for (_,_,b),(_,x,_) in zip(t[j:i],t[j+1:i+1])):continue
   v=value([e[0] for e in t[j:i]],l)
   if v is None:continue
   if not 0<v<=999:break
   start=t[j][1];lpart=s[:start].rstrip();last=lpart[-1:];prev=t[j-1][0] if j else ''
   if last and (last.isdecimal() or last in '–—/−%+-' or last in ',.' and lpart[:-1].rstrip()[-1:].isdecimal()):break
   def conflict(x):return x in block|parts or value([x],l)!=None
   if j and not s[t[j-1][2]:start].strip() and conflict(prev):break
   if j>1 and prev in links and conflict(t[j-2][0]):break
   if i+1<len(t):
    trailer=[a for a,_,_ in t[i+1:i+4]]
    if trailer and trailer[0] in links:trailer.pop(0)
    if trailer and trailer[0] in ('a','one','un','ein'):trailer.pop(0)
    if trailer and trailer[0] in parts:break
   out.append([W[l][unit],v,len(s[:start].encode()),len(s[:end].encode())]);break
 return out

def paired(s,l):
 a=regex(s,l);b=spans(s,l)
 require([[u,v,len(s[:i].encode()),len(s[:j].encode())] for u,v,i,j in a]==b,'unit disagreement')
 return a,b
