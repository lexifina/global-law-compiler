"""Dated indicators and internal textual contrasts; not conclusions about legal force."""
import re,json,gzip,datetime,pathlib
VERSION='1.1'
CHECKS={}
def define(k,name,langs,g):
 CHECKS[k]=dict(name=name,langs=langs.split() if langs!='*' else '*',gate=g)
define('na-07','Boundary coordinates','*','[°º]')
PREG='(?i)onde se l|au lieu de|donde dice|donde se lee|onde se lia'
define('na-14','Day count changes','pt fr es',PREG)
define('na-13','Minister changes','pt fr es',PREG)
define('na-06','Late notice date','pt','(?i)diário da república')
define('na-17','Correction of a correction','pt','(?i)rect?ificaç')
define('na-08','Opening authority citation','de fr','(?i)eingangsformel|visa')
define('na-09','Amendment target scope','en de','(?i)änderungsbefehl|amend §|die angabe|in parts [0-9]')
define('na-16','Restatement corrected','pl de','(?i)neufassung|jednolitego tekstu|jednolitym tekście|tekstu jednolitego|tekście jednolitym|tekst jednolity|zamiast wyraz|zamiast wyrazu')
define('nb-04','Sanction link removed','de nl','(?i)redaktionsversehen|abusievelijk vervallen')
define('nb-05','Vote differs from print','de','(?i)beschlossenen fassung|beschlossene fassung')
define('nc-04','Repeated variant','en lt','(?i)subsections designated|[;.]\\s{1,8}[(]?[a-z0-9]{1,2}\\) |\n[(]?[a-z0-9]{1,2}\\) ')
define('powers','Express grant link','en pt es de it fr pl nl ro',r'(?i)exercise of (the |his |my |her )?powers|ao abrigo d|uso de las facultades|auf grund (de|von)|aufgrund (de|von)|visto l.art|en application de l.art|na podstawie art|gelet op artikel|în temeiul art')
define('promised','Implementation deadline','en es pt fr','(?i)shall make regulations|reglamentar[aá]|regulamenta|décrets d.application')
define('neverstart','Explicit dormant status','en','(?i)not yet (been |come |brought |in )|not been brought')
PT=json.load(gzip.open(pathlib.Path(__file__).with_name('cross_pt.json.gz')))
MON='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
R=lambda p:re.compile(p,re.I|re.S)
PUB=R(r'publicad[ao]s?\s{1,3}n[oa] Diário da República[^;]{0,95}?\b(\d{1,2}) de ([a-zç]{3,10}) de (\d{4})\b')
TWICE=R(r'(?:declara(?:-se)? que a|se rect?ifica a|, a(?= declaração de rect?ificação)|rect?ificar a|por ter saído com inexact?id[ãõ][oe]s? a) (?:declaração de )?rect?ificação n[.º° ]{1,5}[0-9A-Z/-]{2,18}')
COORD=re.compile(r'''(?<![.\d])(\d{1,3})\s{0,2}[°º]\s{0,3}(\d{1,2})\s{0,2}['’′´](?:\s{0,3}(\d{1,2})([,.]\d{1,5})?\s{0,2}(?:[”"″]|''|’’))?\s{0,2}([NSEW])\b''')
ANG=R(r'''\d{1,3}\s{0,2}[°º]\s{0,3}\d{1,2}\s{0,2}['’′´]''')
OLD=R('(?:'+PREG[4:]+')'+r'[^«“"]{0,12}[«“"]([^«»“”"]{1,420})[»”"]')
NEW=R(r'[\s,;:.]{0,9}(?:deve(?:m)? ler-se|deve(?:m)? ler|debe decir|debe leerse|lire|il faut lire)[:\s,]{0,9}[«“"]([^«»“”"]{1,420})[»”"]')
OLD_FR=R(r'au lieu de\s{0,5}:?\s{0,5}«([^«»]{1,420})»')
NEW_FR=R(r'[\s,;:.]{0,9}lire[:\s,]{0,9}«([^«»]{1,420})»')
DAY=R(r'\b(\d{1,4})\s{1,3}(?:d[ií]as|jours)(?:\s{1,3}(úteis|hábiles|consecutivos|seguidos|corridos|naturales|ouvrables|ouvrés|francs|calendaires|consécutifs))?\b')
MIN=R(r"\b(?:directeur|ministr[oea]s?|minist[eèé]rio|ministère)\b.{0,32}?\b(agricultura|ambiente|justiça|justicia|saúde|salud|santé|finanças|finances|hacienda|justice|industrie|industria|intérieur|defesa|defensa|défense|administração interna|économie|economia|trabalho|travail|educação|éducation|educación|cultura|culture|transportes|transports|comércio|ciência|energia|equipamento|juventude|turismo|segurança social|desporto|affaires étrangères|negócios estrangeiros|habitação|affaires financières)\b")
BAS=R(r'(?:In der Eingangsformel.{0,95}?(?:§|Artikel |Art\. )\s{0,4}\d.{0,145}?(?:zu ersetzen|einzufügen|zu streichen)|(?:dans les|dernier|premier|au|aux) visas?.{0,165}?(?:il convient de lire|au lieu de).{0,45}?(?:article|décret|loi|décision) (?:n° )?\d{1,5}.{0,85}?(?:lire|au lieu de).{0,45}?(?:article|décret|loi|décision) (?:n° )?[\d-]{1,15})')
TARGET=R(r'(?:Änderungsbefehl|in Buchstabe|In Nummer).{0,135}?\d[“”].{0,12}?die Angabe „und \d{1,4}“ einzufügen|Amend §.{0,75}?paragraph \([a-z]\).{0,250}?Amend §.{0,75}?paragraph \([a-z]\)\(\d{1,2}\)|in parts [0-9, and]{8,100}[^;]{1,260}?in parts [0-9, and]{8,100}')
REST=R(r'Berichtigung der (?:Bekanntmachung der )?Neufassung|(?:jednolitego tekstu|jednolitym tekście|w tekście jednolitym|tekstu jednolitego|tekst jednolity).{0,480}?(?:zamiast wyraz|skreśla się)')
PEN=R(r'nicht mehr.{0,90}?Rechtsfolge.{0,255}?Redaktionsversehen|redaktionsversehen.{0,140}?(?:Bußgeld|Strafvorschrift)|(?:handhaving|boete|strafbaar).{0,160}?abusievelijk vervallen')
VOTE=R(r'nicht in der vom.{0,80}?beschlossenen Fassung.{0,240}?verkündet|beschlossene Fassung.{0,150}?abweichend.{0,90}?verkündet')
LABEL=re.compile(r'(?:^|[;.\n])\s{0,8}(\(?[a-z0-9]{1,2}\)) (?=\w)')
NOTE=R(r'\beffective\b|as amended|as added|until|version|applicable|expiration|text of|amendments|įsigalioj|redakcij|pakeitim|neteko galios|\b(?:19|20)\d{2}\b')
DORM=R(r'(?:This (?:Act|section)|the (?:Act|section)|section \d{1,3}).{0,80}?\b(?:has not (?:yet )?(?:been brought|come) into (?:operation|force)|is not yet in force)\b')
PROM=R(r'(?:Minister|Secretary of State|government) shall make regulations.{0,150}?within [\w-]{1,14} (?:months?|days)|(?:gobierno|poder ejecutivo).{0,40}?reglamentará.{0,115}?(?:días|meses)|governo.{0,45}?no prazo de .{0,30}?(?:meses|dias).{0,70}?regulamenta|governo regulamenta.{0,125}?no prazo de .{0,28}?(?:meses|dias)|décrets d.application.{0,100}?dans un délai de.{0,24}?mois')
GRANT=R(r'exercise of (?:the |his |my |her )?powers.{0,80}?(?:conferred|vested|granted).{0,35}?(?:section|article|regulation|paragraph)s? \d{1,5}.{0,88}?\b(?:Act|Ordinance|Law|Order|Regulations?|Code)\b|ao abrigo d.{1,55}?artigo \d{1,4}.{0,44}?(?:Lei|Decreto|Código)\b|uso de las facultades.{0,85}?artículo \d{1,4}.{0,55}?(?:ley|decreto|código)\b|auf ?grund (?:de|von).{0,45}?§ {0,2}\d{1,4}.{0,85}?(?:gesetzes|ordnung)\b|visto l.art(?:icolo|\.) \d{1,4}.{1,70}?(?:legge|decreto|codice)\b|en application de l.article .{0,13}?\d{1,4}.{1,45}?(?:code|loi|décret)\b|na podstawie art\. \d{1,4}.{0,70}?ustawy z dnia|gelet op artikel \d{1,4}.{0,55}?van de .{0,40}?wet\b|în temeiul art\. \d{1,4}.{0,40}?din (?:Legea|Ordonanța|Constituția)')
PAIRS={'na-07','na-13','na-14'}
SINGLE={'na-08':(BAS,89,'opening clause citation corrected'), 'na-09':(TARGET,77,'amendment instruction edited; compare scope'), 'nb-04':(PEN,74,'omission and editorial mistake together'), 'nb-05':(VOTE,89,'different text at publication alleged'), 'promised':(PROM,44,'mandatory implementing rule with time limit; check later orders'), 'neverstart':(DORM,42,'express statement of delay; check later commencement')}

def scan(text,lang,level,prov_id,act_id,*,cc,title,enabled):
 t=text; title=title or ''
 if 'na-07' in enabled:
  for m in COORD.finditer(t):
   d,mi,s,frac,side=m.groups();mx=90 if side.upper() in ('N','S') else 180
   if re.search(r'(?i)from there |bearing |direction |azimuth |course ',t[max(0,m.start()-14):m.start()]):continue
   if int(mi)>=60 or int(s or 0)>=60 or int(d)>mx or (int(d)==mx and (int(mi) or int(s or 0) or int((frac or '.0')[1:]))):
    yield 'na-07',*m.span(),94,'DMS field outside normal range; inspect printed map';break
 if enabled & PAIRS and lang in ('fr','pt','es'):
  if lang=='fr' and 'na-07' in enabled:
   for m in OLD_FR.finditer(t):
    z=NEW_FR.match(t,m.end())
    if z and ANG.search(m[1]) and ANG.search(z[1]) and re.findall(r'\d{1,6}',m[1])!=re.findall(r'\d{1,6}',z[1]):yield 'na-07',m.start(),z.end(),96,'coordinate numbers replaced together'
  for m in OLD.finditer(t):
   z=NEW.match(t,m.end())
   if not z:continue
   x,y=m[1].casefold(),z[1].casefold()
   if x==y:continue
   if 'na-07' in enabled and lang!='fr' and ANG.search(x) and ANG.search(y) and re.findall(r'\d{1,6}',x)!=re.findall(r'\d{1,6}',y):yield 'na-07',m.start(),z.end(),96,'coordinate numbers replaced together'
   if 'na-14' in enabled:
    a,b=DAY.findall(x),DAY.findall(y)
    if len(a)==len(b)==1 and a[0][0]==b[0][0] and a!=b:yield 'na-14',m.start(),z.end(),97,'same number of days but counting basis changed'
   if 'na-13' in enabled:
    a,b=MIN.search(x),MIN.search(y)
    if a and b and a[1]!=b[1] and (b[1] not in x or ('ministros' in x and 'ministro ' in y)) and (a[1] not in y or ('ministros' in x and 'ministro ' in y)):yield 'na-13',m.start(),z.end(),91,'different ministerial portfolios in correction'
 if 'na-06' in enabled and cc.lower()=='pt' and act_id in PT:
  m=PUB.search(t[:1200]);date=PT[act_id]
  if m and m[2].lower() in MON:
   try:
    d=datetime.date(int(m[3]),1+MON.index(m[2].lower()),int(m[1]));delta=(datetime.date.fromisoformat(date)-d).days
   except ValueError:delta=-1
   if 60<delta<730 and d>=datetime.date(1998,12,1):yield 'na-06',*m.span(),63 if 65<=delta<=270 else 42,f'first cited publication to indexed effective date {date}: {delta} days; verify notice printing date'
 if 'na-17' in enabled and re.match(r'(?:Declaração de )?Rect?ificação',title,re.I):
  m=TWICE.search(t[:850])
  if m:yield 'na-17',*m.span(),97,'notice names prior correction as target'
 if 'na-16' in enabled:
  m=REST.search(t)
  if lang=='de':
   m=R(r'zu ersetzen|mu(?:ß|ss) es heißen|statt .{1,96}?lies').search(t) if REST.search(title) else None
  if lang=='pl' and not m and R(r"Berichtigung der (?:Bekanntmachung der )?Neufassung|sprostowani.{0,180}?tekst(?:u|em|) jednolit").search(title):m=R(r'zamiast wyraz.{1,160}?(?:powinn|należy)|zu ersetzen|muss es heißen|statt .{1,96}?lies').search(t)
  if m:yield 'na-16',*m.span(),72,'correction refers to consolidated edition; compare prior printing'
 if 'nc-04' in enabled:
  if NOTE.search(t[:240]+t[-700:]):enabled=enabled-{'nc-04'}
  last=None
  for m in LABEL.finditer(t if 'nc-04' in enabled else ''):
   if last and m[1]==last[1] and 29<=m.start()-last.end()<=460:
    n=m.start()-last.end();y=t[m.end():m.end()+n+30];e=re.search(r'[;.\n]',y)
    if e:y=y[:e.start()]
    x=t[last.end():m.start()];b=m.end()+len(y);a=last.start(1)
    if abs(len(y)-n)<21 and not NOTE.search(t[max(0,a-180):b+180]):
     xx,yy=x.lower().split(),y.lower().split();u,v=set(xx),set(yy)
     if len(u)>=6 and xx[:2]==yy[:2] and u!=v and len(u^v)<=max(2,len(u)//6):
      yield 'nc-04',a,b,68,'adjacent near copies with identical label; check editorial history';break
   last=m
 if 'powers' in enabled:
  m=GRANT.search(t[:1900])
  if m:yield 'powers',*m.span(),54 if lang=='en' else 30,'authority reference only; check date, repeal and continuation'
 for k in enabled & SINGLE.keys():
  r,score,why=SINGLE[k];m=r.search(t)
  if m and k=='na-08':
   if lang=='de' and not R(r'\d.{0,70}?durch.{0,80}?\d').search(m[0]):continue
   if lang=='fr':
    z=R(r'(?:article|décret|loi|décision) (?:n° )?([\d-]{1,15})').findall(m[0])
    if len(set(z))<2:continue
  if m and k=='na-09' and m[0].lower().startswith('in parts'):
   lists=R(r'in parts [0-9, and]{8,100}').findall(m[0]); spans=[re.findall(r'\d{1,6}',x) for x in lists]
   if len(spans)!=2 or len(spans[0])==len(spans[1]):continue
  if k=='neverstart' and m and R(r'\b(?:if|list|until|above|pending|unless|where)\b|>').search(t[max(0,m.start()-45):m.end()]):continue
  if m:yield k,*m.span(),score,why
