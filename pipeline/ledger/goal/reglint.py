"""Separate register audit, not a challenge of the deployed rules. Requires independently sourced, scope-checked registry facts."""
import re,datetime as dt
from eu import month,DATE
DAY=re.compile(r'(?i)(?<![\d/])(?:\d{4}-\d\d-\d\d|'+DATE+r')(?![\d/])')
def when(m):
 if m['day']:return dt.date(int(m['year']),month[m['month'].casefold()],int(m['day']))
 return dt.date.fromisoformat(m[0])
def terms(p):return re.compile(r'(?i)(?<!\w)(?:'+p+')(?!\\w)')
block=terms(r'if|unless|subject to|provided|except|however|extension|prolong\w*|extend\w*|not|never|or|si|salvo|no|pr[oó]rrog\w*|sin embargo|sauf|toutefois|pas|prorog\w*|nicht|wenn|außer|sofern|verläng\w*|abweich\w*|non|se|eccetto|excepto|não|exceto|jeżeli|jeśli|nie|chyba|przedłuż\w*|z wyjątkiem|dacă|prelung\w*|nu|excep\w*|except\w*|sauf|vorausgesetzt|unless|provided')
sub=terms(r'articles?|paragraph\w*|chapters?|permit\w*|applications?|authori[sz]ation|deadline\w*|d[eé]lai\w*|chapitre\w*|autorisation\w*|art[ií]cul\w*|permiso\w*|artigo\w*|prazo\w*|licen[çc]\w+|plazo\w*|frist\w*|absatz|kapitel\w*|artikel\w*|erlaubnis|autoriz\w*|articol\w+|termen\w*|capitol\w*|termine|licen[țţz]\w*|ustęp\w*|artyk\w+|pozwolen\w*|rozdział\w*|art|sec\w+|§')
whole=terms(r'act|statute|decre\w*|ordinance|regulation[s]?|order|rules|measure|law|loi|arrêté|décret|règlement|ley|reglamento|norma|orden|geset\w*|verordnung|satzung|legge|regolamento|ordinanza|lege\w*|hotărâre\w*|ordonan\w*|regulament\w*|lei|portaria|ustawa|rozporządzenie|uchwała|zarządzenie|przepisy')
sunset=terms(r'expires?|shall expire|lapses?|cease[sd]? to (?:have effect|apply|be in force|operate)|(?:remain\w* |be |is )?(?:in force|valid|effective) (?:only )?until|comes? to an end|is revoked|abrog\w*|expir\w*|cesse\w*|prendra fin|prend fin|caduc\w*|dejar?[áa]? de (?:tener|producir|estar|surtir|aplicarse)|pierde|perderá|fuera de vigor|außer kraft|endet|erlischt|tritt außer kraft|scade|cess\w*|perde|deixa\w* de (?:vigorar|produzir)|revogad\w*|vigora (?:só )?até|wygasa|traci moc|obowiązuje do|încetează|iese din vigoare|va înceta|se abrogă|valabil\w* până')
# Historical references and overrides apply even when there is a directive verb elsewhere in the sentence.
former=terms(r'previous\w*|rename\w*|called|known|now|formerl?y?|prior|before|old|transfer\w*|replac\w*|transition\w*|until|instead|avant|ancien\w*|désormais|dénomm\w*|appelé\w*|remplac\w*|précéd\w*|anterior\w*|denomin\w*|antes|ahora|antig\w*|transit\w*|sustitu\w*|ehemalig\w*|früher\w*|vorher\w*|bisher\w*|bis|nun\w*|ersetzt\w*|umben\w*|precedent\w*|già|prima|ora|oggi|vechi\w*|fost\w*|până|denum\w*|dawn\w*|poprzed\w*|dotychczas\w*|przed|nazw\w*|atual\w*|agora|era|foi|da data|succed\w*')
role=terms(r'shall|must|send\w*|submit\w*|file\w*|notify|deliver\w*|approv\w*|issue\w*|doit|devra\w*|adress\w*|envoi\w*|transme\w*|dépos\w*|reçoit|délivr\w*|remi\w*|debe\w*|env\w*|present\w*|remit\w*|recib\w*|comuni\w*|muss|sind|hat|erteil\w*|meld\w*|einzureich\w*|vorzulegen|übermittel\w*|ist|sendet|genehmigt|deve\w*|invi\w*|trasme\w*|rilasci\w*|entreg\w*|receb\w*|apresent\w*|trimite\w*|depun\w*|transmit\w*|elibereaz\w*|primește|przekaz\w*|składa\w*|należy|wydaje|doręcz\w*|przesy\w*|otrzymuje|złoż\w*')
def audit(kind,lang,f,text):
 if not isinstance(text,str) or len(text)>600 or lang not in 'en es fr pt de it pl ro'.split():return
 if any(x in text for x in ('"','«','“','”','„','»','‘',';','\n')):return
 if block.search(text):return
 try:
  if kind=='exp':
   if f['status']!='in_force' or f['whole'] is not True or sub.search(text):return
   dates=list(DAY.finditer(text));one=whole.search(text);two=sunset.search(text)
   if len(dates)!=1 or not one or not two or abs(one.start()-two.start())>85:return
   if when(dates[0])<dt.date.fromisoformat(f['asof']):return {'issue':'expired-status review','cue':two.span(),'date':dates[0].span()}
  if kind=='name':
   if dt.date.fromisoformat(f['changed'])>=dt.date.fromisoformat(f['issued']):return
   if former.search(text) or DAY.search(text) or f['new'].casefold() in text.casefold() or len(f['old'])<5:return
   m=terms(re.escape(f['old'])).search(text);r=role.search(text)
   if m and r and abs(m.start()-r.start())<160:return {'issue':'old-name role review','name':m.span(),'cue':r.span()}
 except (TypeError,ValueError,KeyError):return
