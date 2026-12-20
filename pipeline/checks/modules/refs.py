"""Reference checks. Offsets are Python Unicode character offsets, end exclusive.
Keys: independent acts supporting the same date; European label frequencies.
Neither source constitutes a binding interpretation. Corrections are historical.
"""
import re,gzip,json
from pathlib import Path
VERSION='1.0'
MONTH={k:{x:i+1 for i,x in enumerate(s.split())} for k,s in {
 'fr':'janvier février mars avril mai juin juillet août septembre octobre novembre décembre',
 'it':'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre',
 'pt':'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'}.items()}
DAY=r'(?P<day>[0-3]?\d)(?:er|\.º|º|°)?\s{1,4}'
MO=r'(?P<month>[a-zçéû]{3,10})\b'
YR=r'\s{1,4}(?P<year>19\d\d|20\d\d)\b'
NUM=r'\s{1,4}n(?:\.\s{0,2})?[º°o]?\s{0,4}'
DATE={
 'fr':r'\b(?P<kind>loi(?: organique)?|décret|ordonnance)'+NUM+r'(?P<serial>[0-9]{2,4})-(?P<n>\d{1,6})\s{1,4}du\s{1,4}'+DAY+MO+YR,
 'it':r'\b(?P<kind>decreto[ -]legge|decreto legislativo|legge|decreto del presidente della repubblica)\s{1,4}'+DAY+MO+YR+r'\s{0,3},?'+NUM+r'(?P<n>[0-9]{1,5})\b(?![/-])',
 'pt':r'\b(?P<kind>decreto-lei|decreto regulamentar|lei|portaria)'+NUM+r'(?P<n>\d{1,6}(?:-[a-z])?)/(?P<year>\d{2}|\d{4})\s{0,2},?\s{1,4}de\s{1,4}'+DAY+r'de\s{1,4}'+MO}
DATE={k:re.compile(p,re.I) for k,p in DATE.items()}
BAD={'fr':re.compile(r'(?:du pays|régionale|version|arrêté)\s{1,4}$',re.I),
     'it':re.compile(r'(?:decreto[- ]|regionale |provinciale |regione |della regione |costituzionale )$',re.I),
     'pt':re.compile(r'(?:decreto-|regional |dos açores |da madeira )$',re.I)}
def dates(text,lang):
 for m in DATE[lang].finditer(text):
  if BAD[lang].search(text[max(0,m.start()-24):m.start()]): continue
  mm=MONTH[lang].get(m['month'].lower()); day=int(m['day'])
  if not mm or not 1<=day<=31:continue
  y=int(m['year']); y=y+(1900 if y>30 else 2000) if y<100 else y
  if lang=='fr':
   serial=int(m['serial']); y=serial+(1900 if serial>30 else 2000) if serial<100 else serial
  if y<1959 or y>2026:continue
  k='%s:%s:%d:%s'%(lang,m['kind'].lower().replace('decreto legge','decreto-legge'),y,m['n'].lower())
  yield m,k, '%04d-%02d-%02d'%(int(m['year']) if lang=='fr' else y,mm,day)
if __name__=='build_dates':DK,EK={},{}
else:
 with gzip.open(Path(__file__).with_name('refs_keys.json.gz'),'rt') as f:DK,EK=json.load(f)
# Three unambiguous series labels within each language. Exclude combined acts.
SERIES={}
for ls,n in [('en','EEC EC EU'),('de','EWG EG EU'),('fr it es pt ro','CEE CE UE'),('ca','CEE CE UE'),('nl sv','EEG EG EU'),('da no nb nn','EØF EF EU'),('fi','ETY EY EU'),('is','EBE EB ESB'),('pl','EWG WE UE'),('cs','EHS ES EU'),('sk','EHS ES EÚ'),('sl','EGS ES EU'),('hr','EEZ EZ EU'),('bg','ЕИО ЕО ЕС'),('el','ΕΟΚ ΕΚ ΕΕ'),('hu','EGK EK EU'),('et','EMÜ EÜ EL'),('lv','EEK EK ES'),('lt','EEB EB ES'),('mt','KEE KE UE')]:
 for lang in ls.split(): SERIES[lang]=dict(zip(n.split(),('EEC','EC','EU')))
EU1=re.compile(r'\(\s{0,2}([A-ZÀ-ÞΑ-ΩА-ЯØÜ]{2,3})\s{0,2}\)\s{0,4}(?:(?:[nN](?:[rroº°.]|\.[oº°])?\.?|č\.|br\.|št\.|αριθ\.?|αρ\.|№|N:o|Nro)\s{0,4})?(\d{1,4}/\d{2,4})(?![\d/])')
EU2=re.compile(r'(?<![\d/])(\d{2,4}/\d{1,4})/([A-ZÀ-ÞΑ-ΩА-ЯØÜ]{2,3})\b')
EUEND=re.compile(r'\s{0,4}[/,]\s{0,4}(?:Euratom|EURATOM|CFSP|PESC|JHA|GASP)\b')
CORR=re.compile(r'(?i)rectifica|retifica|rectificatif|errat[au]|correcci[oó]|corrigendum|berichtigung|correction|rettifica')
BEFORE=r'(?:[Oo]nde se l[êe]|[Aa]u lieu de|[Oo]n diu|[Dd]onde dice|[Ii]nstead of|[Dd]ove [eè] scritto)'
AFTER=r'(?:deve (?:ler[- ]se|l[eê]r-se)|deverá ler-se|leia-se|lire|hi ha de dir|ha de dir|debe decir|read|leggasi)'
PAIR=re.compile(BEFORE+r'\b[\s:,\.\-]{0,10}+[«“\"]?([^»”\"]{1,280}?)[»”\"]?[\s,;:.\-]{1,10}'+AFTER+r'\b[\s:,\.\-]{0,10}+[«“\"]?([^»”\"\n]{1,280})',re.I)
REL=re.compile(r'\b(?:alínea|número|artigo|parágrafo|article|alinéa|paragraphe|apartat|párrafo|apartado|artículo|letra|articolo|comma) (?:anterior|seguinte|següent|siguiente|précédent|suivant|precedente|successivo)\b|\b(?:preceding|previous|following|next) (?:section|paragraph|subsection|article)\b',re.I)
UNIT=re.compile(r'\b(?:artigos?|alíneas?|números?|n\.?ºs|articles?|alinéas?|apartats?|lletres?|letras?|artículos?|paragraphs?|sections?|articoli|commi|aux)\b',re.I)
GROUP=re.compile(r'\b(?:\d{1,3}(?!\d)|[a-z](?=\)))',re.I)
CUT=re.compile(r'[.;]\s{1,4}(?=[A-Z])|\n')
def changes(s):
 for m in PAIR.finditer(s):
  x=m[1].strip(' .:;\n');y=CUT.split(m[2],1)[0].strip(' .:;\n')
  if not x or not y or x==y:continue
  # quote contents may include unrelated numerals; require an invariant frame
  r=REL.search(x)
  if r and not REL.search(x,r.end()):
   i=r.start();j=r.end(); suffix=x[j:]
   if y.startswith(x[:i]) and y.endswith(suffix):
    repl=y[i:len(y)-len(suffix)]
    if repl.lower()!=r[0].lower() and (REL.fullmatch(repl) or re.fullmatch(r'(?:article|artigo|número|section|paragraph) \d{1,4}(?:\.º)?',repl,re.I)):
     a=m.start(1)+m[1].index(x)+i
     yield 'na-04',a,a+len(r[0]),95,'Published neighbour correction to '+repl
  if not UNIT.search(x):continue
  xx=GROUP.findall(x);yy=GROUP.findall(y)
  if not (2<=len(xx)==len(yy)<=12) or len(set(xx))<2: continue
  frame=GROUP.sub('@',x.lower()); other=GROUP.sub('@',y.lower())
  if frame!=other and not (UNIT.match(frame) and UNIT.sub('',frame,1).strip()==other):continue
  if len({w.isdigit() for w in xx+yy})!=1:continue
  def number(z): return int(z) if z.isdigit() else ord(z.lower()[0])
  ds={number(b)-number(a) for a,b in zip(xx,yy)}
  if len(ds)==1 and 1<=abs(next(iter(ds)))<=3:
   yield 'na-11',m.start(1),m.end(1),95,'Published group correction; shift %+d'%next(iter(ds))

SERIES['fr']['EU']='EU'; SERIES['sk']['EU']='EU'; SERIES['is']['EU']='EU'
# A frequent notation in Dutch and Czech filings is the English label.
VETO=re.compile(r'(?i)\b(?:tributári|tributari|fiscal|fiscaux|tax(?:es|ation)?|impostos?|imp[oô]t|imposte?|steuer|iva\b|finances\b|finanze\b|orçamento do estado|irpef\b|codice tributario|naturalizaç|nomeação|nominati[of]|nomina di|espropriazione|concessão da nacionalidade|expropriaç|ministero del tesoro|avviso pubblico)')
LOCAL=re.compile(r'(?i)regional|régional|regione\b|provinciale|\b(?:região|versão|versione?|versioni|publié|pubblicat[ao]|publicad[ao]|republik|estrangeir[oa])\b')
D_LANG=list(DATE); C_LANG='pt fr es it ca en'.split()
C_GATE=r'(?i)onde se l|au lieu de|on diu|donde dice|instead of|dove [eè] scritto'
CHECKS={
 'nc-01':dict(name='Outlying date for act number',langs=D_LANG,gate=r'(?i)loi|décret|ordonnance|legge|decreto|lei|portaria'),
 'nc-07':dict(name='European instrument series differs from year and number',langs=sorted(SERIES),gate=r'[0-9]/[0-9]'),
 'na-04':dict(name='Published correction of relative reference',langs=C_LANG,gate=C_GATE),
 'na-11':dict(name='Published uniform correction of reference group',langs=C_LANG,gate=C_GATE)}
def series(t,lang):
 vocab=SERIES.get(lang,{})
 for suffix,p in enumerate((EU1,EU2)):
  for m in p.finditer(t):
   label=m[1+suffix]; val=vocab.get(label);k=m[2-suffix];anchor=EK.get(k)
   if not val or not anchor or anchor[0]==val:continue
   a,b=k.split('/'); year=a if suffix or (len(a)==4 and 2015<=int(a)<=2026) else b
   if len(year)==2 and int(year)>=58:y=1900+int(year)
   elif len(year)==4:y=int(year)
   else:continue
   if not 1958<=y<=2026 or y in (1993,2009) or (not suffix and year==b and y>=2015):continue
   top,n,total=anchor
   if ('EEC' if y<1993 else 'EC' if y<2009 else 'EU')!=top:continue
   if EUEND.match(t,m.end()) or 'euratom' in t[max(0,m.start()-60):m.end()+50].lower():continue
   if VETO.search(t[max(0,m.start()-120):m.end()+120]):continue
   yield 'nc-07',m.start(),m.end(),(97 if n>=20 else 92),f'{k}: {n}/{total} European mentions use {top}, consistent with {y} numbering'

def outdates(t,lang):
 from datetime import date
 for m,k,dt in dates(t,lang):
  anchor=DK.get(k)
  if not anchor or anchor[0]==dt:continue
  common,n,total=anchor; before=t[max(0,m.start()-110):m.start()]; after=t[m.end():m.end()+90]
  if LOCAL.search(before[-45:]) or VETO.search(before+' '+after):continue
  try: gap=(date.fromisoformat(dt)-date.fromisoformat(common)).days
  except ValueError: gap=None
  if gap!=None and -1<=gap<=5:continue
  if lang=='pt' and re.match(r' de (?:19|20)[0-9]{2}',after) and after[4:8]!=dt[:4]: continue
  diff=sum(x!=y for x,y in zip(common,dt))
  score=99 if gap==None else (93 if diff==1 else 81 if (common[:7]==dt[:7] or common[-2:]==dt[-2:]) else 63)
  if n<15:score-=6
  yield 'nc-01',m.start(),m.end(),score,f'{dt}; {n}/{total} act-date pairs for this number give {common}'

def scan(text,lang,level,prov_id,act_id,*,cc,title,enabled):
 if not text or VETO.search((title or '')[:400]):return
 if 'nc-01' in enabled and lang in DATE and cc.lower()==lang:
  yield from outdates(text,lang)
 if 'nc-07' in enabled and lang in SERIES:
  yield from series(text,lang)
 if ('na-04' in enabled or 'na-11' in enabled) and lang in C_LANG:
  for row in changes(text):
   if row[0] in enabled and not VETO.search(text[max(0,row[1]-120):row[2]+120]):yield row
 if 'money' in enabled and cc.lower() in MONEY and lang in CHECKS['money']['langs']:
  if not OLD.search(title or ''):yield from bank(text,cc.lower())
 if 'map' in enabled and cc.lower()=='nz' and lang=='en':
  year=re.search(r'\b(?:19|20)\d\d\b',title or '') or re.search(r'\b(?:19|20)\d\d\b',act_id)
  if year:yield from place(text,int(year[0]))
 if lang=='de' and 'nb-01' in enabled and cc.lower()=='de':yield from refer(text)
 if lang=='de' and 'nb-02' in enabled:yield from omissions(text)

# Legacy payment with an action word, not a conversion or historical comparison.
CASH=r'(?<![\d.,])\d{1,10}(?:[. ,]\d{1,3}){0,3}'
MONEY={
'br':(r'(?:Cr\$|Cz\$|NCz\$|CR\$)\s{0,3}'+CASH,r'multa|pagará|pagarão|salário-família|pagamento|vencimento mensal'),
'pt':(CASH+r'\s{0,3}escudos?\b',r'multa|coima|pagará|pagarão|pagamento'),
'it':(r'\blire\s{1,3}'+CASH,r'sanzione amministrativa|ammenda|multa|pagamento'),
'de':(CASH+r'\s{1,3}(?:Deutsche[nr]? Mark|DM)\b',r'Geldbuße|Geldstrafe|Gebühr beträgt|zu zahlen'),
'hr':(CASH+r'\s{1,3}(?:kuna|kune|HRK)\b',r'novčanom kaznom|globom|platiti'),
'es':(CASH+r'\s{1,3}pesetas?\b',r'multa|sanción|pagará|pagarán')}
MONEY={cc:(re.compile(amt,re.I),re.compile(action,re.I)) for cc,(amt,action) in MONEY.items()}
OLD=re.compile(r'(?i)\b(?:euros?|EUR|eura|europske|umrechn|konverz|convers|convert|histórico|antigo|revoga|das Jahr|aufgehoben|bilancio|orçament|crédito|presupuesto|abrogat|sostitu|revocad|redação dada|equival|altera|proračun|derogad|reais|empréstimo|já pag|pago em)|€|(?<![Cc])R\$')
def bank(t,cc):
 a,c=MONEY[cc]
 for m in a.finditer(t):
  s=t[max(0,m.start()-115):m.end()+95]
  if c.search(s) and not OLD.search(s) and not VETO.search(s):
   yield 'money',m.start(),m.end(),50 if cc=='br' else 25,'Legacy currency next to payment or fine; test statutory conversion and dates'
   return
PLACES=re.compile(r'\b(Chatham Islands County|Nelson[-–]Marlborough Region)\b(?! Council)')
HIST=re.compile(r'(?i)histor|previous|former|abolish|before|dissolv|as at|as constituted|repeal|as defined|territory|immediately|supersed|successor|transfer|prior to|then known|replace')
def place(t,year):
 for m in PLACES.finditer(t):
  end=1995 if m[1].startswith('Chatham') else 1992
  if year>end and not HIST.search(t[max(0,m.start()-200):m.end()+200]):
   yield 'map',m.start(),m.end(),65,f'Place abolished in {end}, instrument year {year}; check boundary and succession'

# Missed reference after renumbering is one possible explanation. No conclusion
# about cause without comparing editions. Require a unique nearer lexical match.
PARS=re.compile(r'(?m)^\(([1-9]\d{0,2})\)\s')
REF=re.compile(r'\b([A-ZÄÖÜ][a-zäöüß]{7,45}) (?:nach|gemäß|im Sinne (?:des|von)) (?:Absatz(?:es)?|Abs\.) ([1-9][0-9]{0,2})\b(?![a-z]| (?:und|oder|bis|des §|der Verordnung|in Verbindung))')
COMMON=set('Verfahren Vorschriften Bedingungen Regelungen Regelung Regelungen Entscheidung Voraussetzungen Satzteile Anwendung Bedeutung Maßgaben Maßnahmen Verpflichtungen Ausnahme Anforderungen Bestimmungen Angaben Aufgaben Personen Fällen Unterlagen'.lower().split())
WORD=re.compile('[A-Za-zäöüÄÖÜß]{8,60}')
def refer(t):
 if not REF.search(t):return
 pars=list(PARS.finditer(t));nums=[int(m[1]) for m in pars]
 if len(pars)<3 or nums!=list(range(1,len(nums)+1)):return
 where={};uses=[]
 for n,h in enumerate(pars,1):
  end=pars[n].start() if n<len(pars) else len(t)
  for m in REF.finditer(t,h.end(),end):uses.append((n,m))
  for w in WORD.finditer(t,h.end(),end):where.setdefault(w[0].lower(),set()).add(n)
 for n,m in uses:
  noun=m[1].lower(); dest=int(m[2]); matchset=where.get(noun,set())
  if len(matchset)!=2:continue
  siblings=matchset-{n}
  if noun in COMMON or len(siblings)!=1 or n<=dest or VETO.search(t[max(0,m.start()-80):m.end()+60]):continue
  match=next(iter(siblings))
  if dest<match<n and match-dest<=3:
   yield 'nb-01',m.start(),m.end(),74,f'Noun absent in cited paragraph {dest}, repeated only in {match}; compare amendment history'
OMIT=re.compile(r'(?i)Nichterwähnung|unterbliebene Erwähnung|nicht in (?:den|die) (?:Katalog|Aufzählung|Liste)|fehlende (?:Erwähnung|Aufnahme|Einbeziehung)|Fehlen der|nicht aufgenommen')
ADMIT=re.compile(r'(?i)Redaktionsversehen|redaktionelles Versehen|planwidrige Regelungslücke|versehentlich unterblieben')
NO=re.compile(r'(?i)bewusst|kein(?:e|en|es)? (?:bloßes |redaktionelles )?(?:Redaktionsversehen|Versehen)|nicht (?:um|auf) ein|nicht unterstellt|ausscheid|nicht von einem|ausgeschlossen')
def omissions(t):
 for m in OMIT.finditer(t):
  s=t[max(0,m.start()-200):m.end()+280]
  if '§' in s and ADMIT.search(s) and not NO.search(s) and not VETO.search(s):
   yield 'nb-02',m.start(),m.end(),83,'Apparent recognition of omission in enumeration; verify insertion later and ruling'
CHECKS.update({
 'money':dict(name='Payment in superseded currency',langs='pt es it de hr'.split(),gate=r'(?i)cr\$|cz\$|escudo|lire|deutsche|dm\b|kuna|kune|hrk|peseta'),
 'map':dict(name='Later use of abolished district name',langs=['en'],gate=r'Chatham Islands County|Marlborough Region'),
 'nb-01':dict(name='Paragraph matches later sibling instead',langs=['de'],gate=r' (?:nach|gemäß|im Sinne des|im Sinne von) Abs'),
 'nb-02':dict(name='Omitted member of statutory list',langs=['de'],gate=r'(?i)Redaktionsversehen|redaktionelles Versehen|planwidrige Regelungslücke|versehentlich unterblieben')})
