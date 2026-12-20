"""Local tests on source strings; Python offsets before any folding. Joint driver supplies act heading if separate."""
import re,datetime,unicodedata
VERSION='1.2'
CHECKS={}
def reg(k,name,l,g):CHECKS[k]=dict(name=name,langs=l.split(),gate=g)
COR='na-05 na-12 na-15 nb-03'.split()
opening=r'(?i)onde se l[êe]|onde diz|au lieu de|donde dice|on diu|invece di|anzich[éèe]|místo (?:slov|textu)|instead of|should read|statt |zamiast |în loc de'
for k,n in zip(COR,['Self-description','Units changed in print','Similar word substituted','Responsible party']):reg(k,n,'pt fr es ca it cs en de pl ro',opening+('|Ersatzberecht|Luftfahrzeuge eines Luft' if k=='nb-03' else ''))
reg('nb-06','Loss on copying','en de',r'(?i)drafting (?:error|mistake|oversight)|Redaktionsversehen|legislative (?:error|slip)')
reg('nc-02','Weekday, nearby years','fr en pt es it de nl ro',r'(?i)(?:day|di|dimanche|feira|sábado|domingo|lunes|martes|miércoles|jueves|viernes|dì|sabato|domenica|tag|woch|dag|luni|marți|miercuri|joi|vineri|sâmbătă|duminică)[ ,\n\t]{1,6}(?:[0-9]|[^\x00-\x7f])')
reg('nc-03','Duplicate that cites itself','hr me sr bs cs sk mk sl',r'(?i)stavka |stavku |stavke |stava |odstavce |odstavci |odseku |ставот |става |odstavka ')
reg('nc-06','Heading and signing dates','it fr',r'(?i)dat[oa] a |donn[ée] à |fait à ')
reg('nd-04','Quantity dimension','ja en fr es pt de',r'面積|長さ|高さ|幅員|延長|距離|(?i:square (?:metr|feet|inch|foot|yard|kilom)|mètres carrés|metros quadrados|metros cuadrados|Quadratmeter)')
reg('nd-05','Era boundary','ja',r'(?:令和|平成|昭和|大正)[ 　]?[元1１一]年')
reg('blank','Unresolved drafting field','me sr hr bs mk sl en nl fr de es pt ca ro pl it cs sk',r'(?i)\[insert|\[insérer|\[introdu|\[indic|\[date|\[datum|\[à compléter|\[to be|\[inserir|\[fecha|\[incluir|\[redact|drafting note|note to drafter|xx[./\-]|[./\-]xxxx|[./\-]20xx|[0-9]XXX')
reg('relic','Local authority differs','ja',r'以下「[市町村区]」')
R=lambda p:re.compile(p,re.I)
start=R(opening);pivot=R(r'\b(?:lire|deve[rm]?(?:á|ão)? (?:ler|dizer|ser)[\- ]?(?:se)?|debe decir|ha de dir|s.hi ha de llegir|leggasi|leggi|má být|se uvádí|should read|muss es|muß es|powinno być|se va citi)\b')
end=R(r'[»”"][.,;:]|[;\n]\s{0,3}\d{1,3}[.)]|\.\s{1,4}[A-Z]')
kind=R(r'\b(?:prese[n]te|présent[e]?|este|esta|this|presente)\s{1,4}(decreto(?:-lei)?|lei|ley|ordre|ordonnance|loi|décret|règlement|code|portaria|regulamento|act|order|regulation|law|legge|decree|diploma)\b')
units=re.compile(r'(?<![\d.,])(\d{1,8}(?:[.,]\d{1,5})?)\s{0,4}(kg(?: N)?/ha(?:/any|/an)?|[kMGTmµ]?(?:W|Hz|Bq|J|V|Pa|Wh|L)|[mdckµ]?[mlg]|[ckm]?m[²³23]|ha|t|s|h|bar|kcal|mol|ppm|mg/l|km/h|m/s)(?![\w/])')
roles=[('Ersatzberechtigten','Ersatzverpflichteten'),('Luftfahrzeuge','Luftverkehrsunternehmen'),('credor','devedor'),('locador','locatário'),('employer','employee'),('tenant','landlord'),('buyer','seller'),('propriétaire','locataire'),('créancier','débiteur'),('cessionário','cedente'),('vendedor','comprador'),('acreedor','deudor'),('arrendatário','senhorio'),('importador','exportador')]
confusions=[('renovar','revogar'),('détail','délai'),('interne','externe'),('interno','externo'),('důvodů','důchodů'),('výkonu','výroku'),('público','privado'),('sessão','secção'),('sessão','cessão'),('pode','deve'),('ser','ter'),('forma','norma'),('casa','caso'),('uma','sua'),('pelo','polo'),('estado','estudo'),('maior','menor'),('decreto','direito'),('conta','consta'),('carta','carga'),('caso','cabo'),('civil','cível'),('concelho','conselho'),('prazo','preço'),('data','dada'),('ordinário','originário'),('plano','pleno'),('após','aos'),('efeito','defeito'),('ou','ao'),('publicação','aplicação'),('valor','vapor'),('section','session'),('public','pubic'),('form','from'),('casual','causal'),('allocation','location'),('décret','débit')]
words=R(r'[^\W\d_]{2,30}')

def pairs(t):
 for m in start.finditer(t):
  mid=pivot.search(t,m.end(),m.end()+900)
  if not mid or start.search(t,m.end(),mid.start()):continue
  stop=min(len(t),mid.end()+max(70,mid.start()-m.end()+45));e=end.search(t,mid.end(),stop)
  if e:stop=e.start()
  yield m.end(),t[m.end():mid.start()],t[mid.end():stop]

def corrected(t,active):
 for off,a,b in pairs(t):
  if 'na-05' in active:
   x=kind.search(a);y=kind.search(b)
   if x and y and 'diploma' not in (x[1].lower(),y[1].lower()) and x[1].lower()!=y[1].lower() and x.start()<85 and y.start()<85:yield 'na-05',off+x.start(),off+x.end(),98,'correction: '+y[0]
  if 'na-12' in active:
   ua=list(units.finditer(a));ub=list(units.finditer(b))
   if len(ua)==len(ub):
    for x,y in zip(ua,ub):
     if x[1]==y[1] and x[2]!=y[2] and {x[2],y[2]}!={'l','L'}:yield 'na-12',off+x.start(),off+x.end(),95,'corrected to '+y[0]
  for k,terms in [('na-15',confusions),('nb-03',roles)]:
   if k not in active:continue
   aa={x[0].lower():x for x in words.finditer(a)};bb={x[0].lower() for x in words.finditer(b)}
   for u,v in terms:
    u,v=u.lower(),v.lower()
    if v in aa and u in bb:u,v=v,u
    if u in aa and v in bb and u not in bb and v not in aa and abs(aa[u].start()-b.lower().index(v))<=18 and not re.search(r'(?i)\b(?:imposto|taxation|impôt|tassa|fiscal|IVA)\b',a+b):
     x=aa[u];yield k,off+x.start(),off+x.end(),96,'correction: '+v
months='''fr janvier février mars avril mai juin juillet août septembre octobre novembre décembre
en January February March April May June July August September October November December
es enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre
pt janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro
it gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre
de Januar Februar März April Mai Juni Juli August September Oktober November Dezember
nl januari februari maart april mei juni juli augustus september oktober november december
ro ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie'''
days='''lundi mardi mercredi jeudi vendredi samedi dimanche
Monday Tuesday Wednesday Thursday Friday Saturday Sunday
lunes martes miércoles jueves viernes sábado domingo
segunda-feira terça-feira quarta-feira quinta-feira sexta-feira sábado domingo
lunedì martedì mercoledì giovedì venerdì sabato domenica
Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag
maandag dinsdag woensdag donderdag vrijdag zaterdag zondag
luni marți miercuri joi vineri sâmbătă duminică'''
M={};D={};rx={};rdate={}
for mon,week in zip(months.lower().splitlines(),days.lower().splitlines()):
 l,*M0=mon.split();M[l]=M0;D[l]=week.split()
 date=r'(\d{1,2})(?:\.|er|º|st|nd|rd|th)?\s{1,5}(?:de )?('+'|'.join(M0)+r')\s{1,5}(?:de )?((?:18|19|20)\d\d)\b'
 rdate[l]=R(date);rx[l]=R(r'\b('+'|'.join(D[l])+r')[ ,\n\t]{1,6}'+date)
def parse(l,d,m,y):
 try:return datetime.date(int(y),M[l].index(m.lower())+1,int(d))
 except ValueError:return None

def weekday(t,l):
 for a in rx[l].finditer(t):
  x=parse(l,*a.groups()[1:]);w=D[l].index(a[1].lower())
  if not x or x.weekday()==w:continue
  why='calendar: '+D[l][x.weekday()];rank=88
  for y in [x.year-1,x.year+1]:
   try:
    if x.replace(year=y).weekday()==w:why+='; fits '+str(y);rank=96
   except ValueError:pass
  yield 'nc-02',a.start(),a.end(),rank,why
sign=R(r"\b(?:Dat[oa] a [^,\n]{1,55},[ \n]{0,6}add[iì][’']?|(?:Donné|Fait) à [^,\n]{1,55}, le)\s{1,5}")
def dates(t,title,l,pr):
 if l=='it' and '#sig' not in pr:return
 if l=='fr' and R('approbation|homologation|approuvant|autorisant|annexe|convention').search(title):return
 if l=='fr' and not R(r'^(?:arrêté|décret|ordonnance|loi|décision|règlement)\b').search(title):return
 a=rdate[l].search(title,0,140)
 if not a:return
 x=parse(l,*a.groups());s=sign.search(t)
 if not x or not s:return
 b=rdate[l].match(t,s.end())
 if not b:return
 y=parse(l,*b.groups())
 if y and x!=y and sum(i==j for i,j in zip(x.timetuple()[:3],y.timetuple()[:3]))>=2:
  yield 'nc-06',b.start(),b.end(),94 if l=='it' else 70,'heading: '+a[0]

label=re.compile(r'(?:^|\n|[.。;:] )[ \t]{0,5}\(([1-9]\d?)\)')
ref=R(r'\b(?:stavk[au]|stava|odstavce|odstavci|odseku|ставот|става|odstavka)\s{1,4}([1-9]\d?)\b(?:\.? (?:ovoga|ovog|tega|овог|на овој) (?:člana|članka|člena|члана|член))?')
def selfref(t):
 prev=None
 for m in label.finditer(t):
  if prev==m[1]:
   r=ref.search(t,m.end(),m.end()+170)
   if r and r[1]==prev and not re.match(r'\.\d',t[r.end():r.end()+3]) and not R(r'članka \d|[»“]\(|Odredbom|ovom stavku|Članak \d').search(t[m.end():r.start()]) and not label.search(t,m.end(),r.start()) and not R(r'článku|§|člana \d|članka \d|členu \d').search(t,r.end(),r.end()+24):
    yield 'nc-03',m.start(1),r.end(),96 if 'ov' in r[0] else 75,'repeated label cites same number'
  prev=m[1]

dim=R(r'(?:面積(?:が|の|は|に|を|約|合計|一)?[ 　\n]{0,5}[0-9０-９.．,，一二三四五六七八九十百]{1,10}[ 　]{0,3}メートル|(?:高さ|幅員|距離|長さ|延長)(?:が|の|は|に|を|約)?[ 　\n]{0,5}[0-9０-９.．,，一二三四五六七八九十百]{1,10}[ 　]{0,3}平方メートル|\b(?:height|width|depth|distance|length|hauteur|largeur|altura|largura|anchura|breite|höhe)\b[^.;:,0-9\n]{0,25}\d{1,6}(?:[.,]\d{1,3})?\s{0,4}(?:square (?:metres?|meters?|feet|inches|foot|yards?|kilometres?)|mètres carrés|metros quadrados|metros cuadrados|Quadratmeter)\b)')
era=re.compile(r'(令和|平成|昭和|大正)[ 　]?[元1１一]年([0-9０-９一二三四五六七八九十]{1,2})月([0-9０-９一二三四五六七八九十]{1,3})日')
def num(x):
 if x.isdigit():return int(x)
 if '十' in x:
  a,_,b=x.partition('十');return (num(a) if a else 1)*10+(num(b) if b else 0)
 return int(''.join(str('〇一二三四五六七八九'.index(c)) for c in x))
def eras(t):
 for a in era.finditer(t):
  y,m,d={'令和':(2019,5,1),'平成':(1989,1,8),'昭和':(1926,12,25),'大正':(1912,7,30)}[a[1]]
  try:x=datetime.date(y,num(a[2]),num(a[3]))
  except ValueError:continue
  if x<datetime.date(y,m,d):yield 'nd-05',a.start(),a.end(),98 if '施行' in t[a.end():a.end()+16] else 90,'era begins '+str(datetime.date(y,m,d))
place=R(r'(?<!\w)(?:XX[.\-/](?:XX|\d{1,2})[.\-/](?:(?:19|20)\d{2}|20XX)|[0-3]?\d[.\-/](?:XX|\d{1,2})[.\-/]20XX)(?!\w)|\[(?:insert|insérer|introduire|inserir|incluir|à compléter|to be (?:specified|inserted)|indicar) (?:the |la |a |o |le )?(?:date|data|fecha|reference|number|numéro|name|title|référence|número)[^\]\n]{0,45}\]|\b(?:drafting note|note to drafter):')
form=R(r'\b(?:form|formulaire|model|modèle|specimen|sample|annex|template|application|signature|applicant|formulário|exemplo|submitted by|declaration|letter|tenderer|contractor|modelo|obrazac|prilog|образац|formato|exemple|hereby|undersigned|agreement)\b')
def blanks(t,title):
 if form.search(title):return
 for a in place.finditer(t):
  prox=t[max(0,a.start()-155):a.end()+155]
  if '20xx' in a[0].lower() or re.search(r'\b(?:NCB|CB|TARGET|TIPS|TARGET2|MCA|DCA|T2S|RTGS)\b',prox) or form.search(prox) or (a[0].startswith('[') and not R(r'\b(?:shall|must|entry into force|entre en vigueur|enters into force|directive|regulation|article|entered into force)\b').search(prox)):continue
  yield 'blank',a.start(),a.end(),97 if 'XX' in a[0] else 77,'unfilled field in running text'
mun=r'[一-龥々ヶァ-ヶぁ-ん]{1,9}?[市町村区]'
own=R('^('+mun+')');other=R(r'(?:^|[。、\s])('+mun+r')[（(]以下「([市町村区])」')
def local(t,title):
 first=own.search(title)
 if not first or not title.endswith(('条例','規則','要綱','規程')):return
 for mo in other.finditer(t):
  if not re.search(r'^(?!京都市).{0,8}都市|港湾|法人|[ぁ-ん]|東京都',first[1]) and not re.search(r'^本[市町区村]$|[ぁ-ん]|東京都',mo[1]) and mo[1].replace('ヶ','ケ')!=first[1].replace('ヶ','ケ') and mo[1]!=first[1] and first[1][-1]==mo[1][-1]==mo[2] and not title.startswith(mo[1]) and mo[1] not in title and first[1] not in mo[1] and not R('合併|協定|組合|委託|共同|広域|交流|協議会|連携|相互|旧').search(title+t[:220]):
   yield 'relic',mo.start(1),mo.end(),75,'local authority differs from title: '+first[1]
party=R(r'oder einen sonstigen Ersatzberechtigten auf ihn über|Luftfahrzeuge eines Luftverkehrsbetriebs')
slip=R(CHECKS['nb-06']['gate']);loss=R(r'\b(?:omitted|omission|missing|dropped|lost|excluded|disappeared|entfallen|ausgelassen|übersehen|fehlt|unterblieben|gestrichen)\b');copy=R(r'\b(?:copied|transposed|transposition|previous|consolidation|re-?enactment|former|carried (?:over|forward)|recodification|Übernahme|übernommen|Neufassung|Vorgänger|früheren)\b')
def scan(text,lang,level,prov_id,act_id,*,cc,title,enabled):
 t=text
 if any(k in enabled for k in COR):yield from corrected(t,enabled)
 if 'nb-03' in enabled and lang=='de':
  for x in party.finditer(t):yield 'nb-03',x.start(),x.end(),93,'exceptional role in liability clause'
 if 'nb-06' in enabled:
  for x in slip.finditer(t):
   window=t[max(0,x.start()-280):x.end()+280]
   if loss.search(window) and copy.search(window) and not R(r'not (?:a |an? mere )?(?:drafting|legislative)|kein Redaktionsversehen').search(window):yield 'nb-06',x.start(),x.end(),76,'reported omission on transfer'
 if 'nc-02' in enabled:yield from weekday(t,lang)
 if 'nc-03' in enabled:yield from selfref(t)
 if 'nc-06' in enabled:yield from dates(t,title,lang,prov_id)
 if 'nd-05' in enabled:yield from eras(t)
 if 'nd-04' in enabled:
  for x in dim.finditer(t):
   if R('面積|延長|長さ|若しくは|又は|及び').search(t[max(0,x.start()-18):x.start()]) or R('又は|若しくは|及び|未満.{0,12}端数').search(t[x.end():x.end()+19]) or ('平方メートル' in x[0] and R('未満|以下|以上').search(t[x.end():x.end()+4]) and not R('が|の|に|は|を').search(x[0])):continue
   if not R('respectively|per |area|surface|parcel|by |floor|site|lot |for each|につき[０-９0-9]メートル|メートル以上の高さ').search(t[x.start():x.end()+12]):yield 'nd-04',x.start(),x.end(),90,'linear and area units differ'
 if 'blank' in enabled:yield from blanks(t,title)
 if 'relic' in enabled:yield from local(t,title)
