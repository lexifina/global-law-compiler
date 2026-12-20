"""Literal single quantity, written twice. No normalization across number systems."""
import re
from filters_logic import nums,nval,amend
I=re.I
langs={}
def register(lang,w,u,p,more='',aliases=None):
 names={s:i+1 for i,s in enumerate(w.split())};names.update({s:(i+2)*10 for i,s in enumerate(more.split())});names.update(aliases or {})
 langs[lang]=names,u,p
register('en',' '.join(nums),r'days?|hours?|weeks?|months?|years?|members?|persons?|copies|votes?|seats?|employees?|workers?|minutes?|meetings?|metres?|meters?',r'within|throughout|for|of|in|by|to|than|every|exceed|after|before|least|most|be|is|are|consist of|following|plus|additional|next|last','twenty thirty forty fifty sixty seventy eighty ninety')
assert all(langs['en'][0][w]==nval(w) for w in nums)
register('es','uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte',r'días?|horas?|semanas?|mes(?:es)?|años?|miembros?|personas?|copias?|votos?|trabajadores|minutos?|metros?',r'de|por|dentro de|en|durante|hasta|a|serán?|menos|más|cada|los|las|a los|con','veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa',{'un':1,'una':1})
register('pt','um dois três quatro cinco seis sete oito nove dez onze doze treze catorze quinze dezasseis dezassete dezoito dezanove vinte',r'dias?|horas?|semanas?|m[eê]s(?:es)?|anos?|membros?|pessoas?|cópias?|votos?|trabalhadores|minutos?|metros?',r'de|por|dentro de|em|durante|até|a|será|serão|menos|mais|cada|os|as|com','vinte trinta quarenta cinquenta sessenta setenta oitenta noventa',{'uma':1,'duas':2,'quatorze':14,'dezesseis':16,'dezessete':17,'dezenove':19})
register('fr','un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf vingt',r'jours?|heures?|semaines?|mois|ans?|années?|membres?|personnes?|exemplaires?|voix|salariés?|minutes?|mètres?',r'de|par|dans|pour|pendant|à|est|soit|moins|plus|tous les|les|avec','vingt trente quarante cinquante soixante',{'une':1,'quatre-vingts':80})
register('it','uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove venti',r'giorn[io]|or[ae]|settiman[ae]|mes[ei]|ann[io]|membr[io]|person[ae]|copi[ae]|vot[io]|lavoratori|minut[io]|metr[io]',r'di|per|entro|da|almeno|sono|oltre|ogni|è','venti trenta quaranta cinquanta sessanta settanta ottanta novanta',{'un':1,'una':1})
register('de','eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn zwanzig',r'tage?n?|tag|stunden?|wochen?|monate?n?|jahre?n?|mitglieder[n]?|personen|stimmen|minuten|meter[n]?',r'von|für|binnen|in|auf|als|mindestens|höchstens|beträgt|je|nach|vor|mit|sind|ist','zwanzig dreißig vierzig fünfzig sechzig siebzig achtzig neunzig',{'ein':1,'einem':1,'einen':1,'einer':1,'eine':1})
register('ru','один два три четыре пять шесть семь восемь девять десять одиннадцать двенадцать тринадцать четырнадцать пятнадцать шестнадцать семнадцать восемнадцать девятнадцать двадцать',r'дней|дня|день|час(?:ов|а)?|недел[ьи]|месяц(?:ев|а)?|лет|года?|член(?:ов|а)?|лиц|экземпляр(?:ов|а)?|голос(?:ов|а)?|работников|минут',r'на|в|за|через|не менее|не более|составляет|по','двадцать тридцать сорок пятьдесят шестьдесят семьдесят восемьдесят девяносто',{'одну':1,'две':2})
register('id','satu dua tiga empat lima enam tujuh delapan sembilan sepuluh sebelas',r'hari|jam|minggu|bulan|tahun|anggota|orang|suara|pekerja|menit|meter',r'dalam|atas|selama|untuk|paling lama|paling sedikit|paling banyak|paling lambat|setiap|sebanyak|adalah|dari')
register('tr','bir iki üç dört beş altı yedi sekiz dokuz on',r'gün|saat|hafta|ay|yıl|üye|kişi|oy|dakika|metre',r'az|çok|içinde|her|olarak|süresi|ise|en fazla','yirmi otuz kırk elli altmış yetmiş seksen doksan')
for tag,fig,u,p in [('zh','一二三四五六七八九十',r'日|天|小時|小时|週|周|個月|个月|月|年|人|名|份|票|分鐘|分钟',r'於|于|為|为|計|计|共|有|達|达|滿|满|至|以|逾|過|过|每|後|后|前|限|應|应|在|第'),('ko','일이삼사오육칠팔구십',r'일|시간|주|개월|년|인|명|부|표|분',r'은|는|에|이|가|로|간|후|전|최소|최대|이내에|매|각')]:
 names={s:i+1 for i,s in enumerate(fig)}
 for i in range(1,10):
  for j in range(10):names[(fig[i-1] if i>1 else '')+fig[9]+(fig[j-1] if j else '')]=i*10+j
 langs[tag]=names,u,p
# Cue is deliberately broader than the parser. Both accept only literal adjoining units.
s=r'[ \u00a0\t]*';d='[1-9][0-9]?' ;w=r'[^\W\d_]{1,18}(?:-[^\W\d_]{1,8})?';op='[(（]';cl='[)）]'
u='(?:'+'|'.join(x[1] for x in langs.values())+')'
form=f'(?:({d}){s}({op}){s}({w})|({w}){s}({op}){s}({d})){s}({cl}){s}({u})'
cue='(?i)'+form.replace(s,r'[ \x{A0}\t]*').replace(r'[^\W\d_]',r'\p{L}')
rx=re.compile(form,I);quick=re.compile(r'[(（][ \t\xa0]*(?:[1-9]\d?|[^\W\d_]{1,18}(?:-[^\W\d_]{1,8})?)[ \t\xa0]*[)）]')
# In scripts with no whitespace, letters before the count must be explicit introducers too.
ctx={k:(re.compile('(?:'+y+')',I),re.compile((r'(?:' if k in ('zh','ko') else r'(?<![\w\-])(?:')+z+r')\s*$',I)) for k,(_,y,z) in langs.items()}
stop=re.compile(r'(?:[0-9\u00bc-\u00be\u2150-\u215f½⅟+\-−,.=:×/–%]|\b(?:point|comma|hundred|thousand|million|billion|thirds?|half|quarter|per|cent|virgule|mille|ciento|mil|hundert|по))\s*$',I)
# Leading prefix check rejects tails of larger phrases (e.g. 'hundred and three').
rxpost=re.compile(r'\s*(?:[/%×]|\b(?:and a half|and one half|y medio|e meio|et demi|and a quarter)\b)',I)
def pairs(t):
 if not quick.search(t) or amend.search(t):return
 for orig in rx.finditer(t):
  m=orig
  if m[4] and m[4][0] in "於于為为計计共有達达滿满至以逾過过每後后前限應应在第":
   pos=m.end(4)
   while pos>m.start(4) and t[pos-1] in "一二三四五六七八九十":pos-=1
   if pos in (m.end(4),m.start(4)):continue
   m=rx.match(t,pos)
  n,j,r=(1,3,2) if m[1] else (6,4,5)
  if (m[r],m[7]) not in [('(',')'),('（','）')]:continue
  word=m[j].lower();unit=m[8];p=t[max(0,m.start()-90):m.start()];post=t[m.end():m.end()+45]
  if stop.search(p) or rxpost.match(post):continue
  for k,(names,_,_) in langs.items():
   if word not in names or not ctx[k][0].fullmatch(unit):continue
   if k not in ('zh','ko') and (m.end(1 if r==2 else 4)==m.start(r) or m.end(7)==m.start(8) or re.match(r'[\w-]',post)):continue
   if k=='zh' and post.startswith(('期','度','程','均','以外','分之')):continue
   if k=='ko' and re.match('[가-힣]',post) and not re.match('은|는|을|를|이|가|으|로|에|간|후|전|까지|부터|내|만|의|씩',post):continue
   if p.strip():
    before=ctx[k][1].search(p)
    if not before or stop.search(p[:before.start()]):continue
    if k not in ('zh','ko') and not p[-1].isspace():continue
   a,b=int(m[n]),names[word];fields=[('quantity',dict(value=val,unit=unit,notation=label),*m.span(i)) for val,i,label in ((a,n,'decimal'),(b,j,k))]+[('unit',unit,*m.span(8)),('what','duplicate-form',*m.span())]
   yield 'number-pair','B','bounds',dict(lower=a,upper=b),fields
   yield 'number-pair','B','bounds',dict(lower=b,upper=a),[fields[1],fields[0],*fields[2:]]
   break
