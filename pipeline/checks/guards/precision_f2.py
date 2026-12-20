"""F2 precision rules (flag review F2, 17 Dec 2026). Context screens for the high-volume detectors.
screen(x) -> rule name (flag becomes 'filtered' with that name) or None (kept).
x: k (dup/par/num/eu/other/gap), lang, tok (flagged text t[a:b]), pre (up to 400 chars before a), post (after b),
   rule (detector sub-rule), tag, prov.  Learned lexicons (dev split only) live in lex.json next to this file.
Every rule has a test from real cases in test_rules.py; measured in eval.json (held-back test split)."""
import re,json,os
VERSION='f2-2026-12-17c'
_here=os.path.dirname(os.path.abspath(__file__))
_lex=[p for p in (os.path.join(_here,'precision_f2_lex.json'),os.path.join(_here,'lex.json')) if os.path.exists(p)]
LEX=json.load(open(_lex[0])) if _lex else {}
DUPLEX={tuple(k.split('\t')) for k in LEX.get('dup',[])}
WLEX={tuple(k.split('\t')) for k in LEX.get('wording',[])}
WSTRICT={tuple(k.split('\t')) for k in LEX.get('wording_strict',[])}
WWORD={tuple(k.split('\t')) for k in LEX.get('wording_word',[])}
def norm(s):return re.sub(r'\s+',' ',s.lower()).strip()
def ins_word(x):
  m=re.search(r':"([^"]*)"$',x.get('tag',''));return (m[1] if m else '').lower()
# ---------------- Repeated word ----------------
FUNC=set('the and of to in shall under any be is for on that by or are as it at this from with which such other into upon than para pour avec dans sous sobre entre como para todos todas della delle degli nella sulla dalla '.split())
EN_STOP=set('the a an this that these those is are was were be been being has have had shall may will would can could must should do does did not no of to in on at by for from with as or and but if which who whom whose it its he she they we you i his her their our any all each every such same other there here than then so also only'.split())
PARTICLE={'di','de','da','du','van','von','del','della','dos','das'}
def dup(x):
  t=x['tok'];w=t.split();pre=x['pre'];post=x['post']
  if len(w)!=2:return None
  if re.match(r'[-‐‑]\w',post):return 'dup_hyphen_compound'           # 'by by-law', 'di di-stress': second token starts a hyphenated word
  a,b=w
  if a[:1].islower() and b[:1].isupper():
    if len(a)>=4 and norm(a) not in FUNC and '\n' in t:return 'dup_case_change'      # 'beekdalen Beekdalen', 'prisoners\nPrisoners': catchword/heading run into text
    if norm(a) in PARTICLE and re.match(r'\s*[A-ZÀ-Ý]',post):return 'dup_surname_particle'   # 'nei confronti di Di Domenico': surname with particle
  if a[:1].isupper() and b[:1].isupper() and not (a.isupper() and b.isupper()):return 'dup_titlecase_pair'   # names: 'Arbeláez Arbeláez', 'Walla Walla'
  if a.isupper() and b.isupper() and (len(a)>=5 or '\n' in t):return 'dup_caps_heading'  # repeated running heads 'ARTICLE ARTICLE', 'SCHEDULE\nSCHEDULE'
  if a[:1].isupper() and a[1:].islower() and b.islower() and len(a)>=4 and norm(a) not in FUNC and not re.search(r'(?:^|\n|[.:;!?])\s*(?:\w{1,4}[.)]\s*)?$',pre):return 'dup_tautonym'   # species 'Gallus gallus', 'Bison bison'
  l=(x.get('lang') or '').split('-')[0];n=norm(t)
  nw=(re.findall(r'[^\W\d_]+',post[:40]) or [''])[0]
  if l=='en' and n=='that that' and nw.islower() and nw not in EN_STOP and not re.search(r'(?<![su])s$|ed$',nw):return 'dup_that_that_noun'   # 'ensure that that dog wears': conjunction + demonstrative
  if l in ('de','nl','fr','lb','it') and n in ('die die','der der','den den','dem dem','das das','dat dat','deren deren','dessen dessen') and re.search(r',\s*(?:(?:in|an|auf|aus|bei|für|gegen|mit|nach|über|unter|von|vor|zu|durch|ohne|um|zwischen|hinter|neben|seit|wegen|während|gemäß|aan|op|met|van|voor|door|bij|naar|uit|over|onder)\s+)?$',pre):
    return 'dup_relative_pronoun'                                       # ', die die Behörde', ', in der der Antragsteller': (preposition +) relative pronoun + article
  if (l,n) in DUPLEX:return 'dup_lexicon_legit'                         # learned: pairs legitimate in that language (dev verdicts)
  return None
# ---------------- Punctuation ----------------
def par(x):
  t=x['tok'];pre=x['pre'];post=x['post']
  if t==')' and re.search(r'(?:</sup>|[\*†‡]+|[¹²³⁰-⁹]+|(?<=[^\W\d_])\d{1,3})\s?$',pre):return 'par_footnote_marker'   # 'odpadu2)', '<sup>5</sup>)', 'Kčs.**)'
  if t==')' and re.search(r'(?:^|\n|[“"„«‘\'])[ \t]*[\w]{1,4}\.?$',pre):return 'par_label_at_line_or_quote'           # '“n) Suspender', '\nb) ...'
  return None
# ---------------- Numbers and dates ----------------
MULT=r'(?:hundred|thousand|cien|ciento|cientos|\w+cientos|\w+cientas|mil|cent|cents|mille|cem|cento|\w+centos|\w+centas|duzentos|trezentos|ratus|ribu|sto|hundert|tausend|cento|duecento|trecento)'
try:NUMV={l.replace('-','_'):{w.lower():int(n) for w,n in d.items()} for l,d in json.load(open('/data/lint/work/detect/deps/regions.json')).items() if '_' not in l}
except Exception:NUMV={}
NUMW=r'(?:hundred|thousand|cien|ciento|cientos|doscient\w*|trescient\w*|cuatrocient\w*|quinient\w*|seiscient\w*|setecient\w*|ochocient\w*|novecient\w*|mil|cent|cents|mille|cem|cento|duzent\w*|trezent\w*|quatrocent\w*|quinhent\w*|seiscent\w*|setecent\w*|oitocent\w*|novecent\w*|ratus|ribu|puluh|sto|tysiąc\w*|hundert|tausend|and|y|e|et|und|i)'
nd_quote=re.compile(r'(?is)(?:onde\s+se\s+l[êe]|donde\s+dice|m[ií]sto\s+slov|au\s+lieu\s+de|in\s+luogo\s+d|errat[ao]\s+(?:indicazione|corrige)|em\s+vez\s+de|în\s+loc\s+de|where\s+it\s+(?:reads|says)|anstatt|statt\s+der|deve\s+ler-se)[^.;]{0,160}$')
nd_sign=re.compile(r'(?ix)(?:\b(?:n|no|nr|num|núm|nro|nos)\s?[.°º§]?\s?[°º]?|n\.\s?º|n\.\s?°|\bn\.os|\bnumero|\bnúmero|\bnumber|\bč\.|\bgaceta|\bbolet[ií]n(?:\s+judicial)?|\bencuesta|\balcance)\s*$')
def notdate_current(pre,tok,post):   # the detector's notdate() as fixed today (rules.py acc-dates 17 Dec); older flags predate it
  m=re.match(r'\D*?(\d{1,2})',tok);day=int(m[1]) if m else -1
  if nd_quote.search(pre[-220:]):return True
  if re.search(r"(?<!\d)\d{1,3}[,.]\Z",pre):return True
  if nd_sign.search(pre.rstrip()):return True
  if day==0 and (re.search(r'(?:^|\W)[1-3]\s$',pre) or re.search(r'[lI]$',pre) and not re.search(r'(?i)\bdel$',pre)):return True
  if re.match(r'\s*/\s*\d{2,4}',post[:8]):return True
  return False
CONJ={'and','y','e','et','und','i','și','si','a','en','og','och','ve','és','ja','un','ir','и'}
def num(x):
  r=x.get('rule') or '';t=x['tok'];pre=x['pre'];post=x['post']
  if r.startswith('values'):
    m=re.match(r'([^\W\d_][\w\s-]*?)\s*\((\d{1,7})\)\s*$',t)
    if m:
      n=NUMV.get((x.get('lang') or '').split('-')[0].replace('-','_'),{}).get(norm(m[1]).replace('-',' '));d=int(m[2])
      if n and d>n and str(d).endswith(str(n)) and re.search(r'\b'+MULT+r'(?:[\s-]+(?:and|y|e|et|und|i))?[\s-]*$',pre[-30:],re.I):return 'num_compound_numeral'   # 'ciento ochenta (180)', 'two hundred and fifty (250)': the detector read only the tail
      if n and d>n:
        ws=re.findall(r'[^\W\d_]+',pre[-40:])
        if ws and ws[-1].lower() in CONJ:ws=ws[:-1]
        pv=NUMV.get((x.get('lang') or '').split('-')[0],{}).get(ws[-1].lower()) if ws else None
        if pv and pv+n==d:return 'num_compound_numeral'                # 'četrdeset i pet (45)', 'simts astoņdesmit (180)': tens/hundreds word before the term
  if r.startswith('year'):
    if re.search(r'\D\d{3}$',t) and re.match(r'\s{1,3}\d(?!\d)',post):return 'num_split_year'   # '1 July 202 2', '3 maggio 201 9': OCR/layout split, not a 3-digit year
  if r.startswith('invalid'):
    if notdate_current(pre,t,post):return 'num_not_a_date_current'
  if r.startswith('weekday'):
    if re.match(r'Mar\b',t) and re.search(r'\bdel\s*$',pre) or re.match(r'Sun\b',t) and re.search(r'\b(?:The|in)\s*$',pre):return 'num_weekday_in_name'   # 'Viña del Mar, 2 de…' (city), '(The Sun 11 Jul 1931' (newspaper)
  return None
# ---------------- Dead references ----------------
EUNUM=r'(?:\d{2,4}/\d{1,4}(?:/[A-ZÉ]{2,8})?|No\.? ?\d{1,4}/\d{2,4}|nr\.? ?\d{1,4}/\d{2,4})'
TITLEW=r'(?i)(?:repeal|amend|adapt|pursuant|supplement|implement|laying down|derog|abrog|modifi|remplaç|intrek|wijzig|aufheb|änder|durchführ|temeiul|de adaptare|modific|upphäv|ophæv|ændr|kumo|uchyl|zmieniaj|revog|alter|endret|sostitu|sosistu|módosít|hatályon kív|replac|keičia|keičiant|panaikin|groza|atceļ|muut|zrušen|zmen|изменя|отменя|τροποπ|καταργ)'
OBJW=r'(?i)(?:repealing|amending|and repealing|abrogeant|modifiant|zur aufhebung (?:de[rs])?|zur änderung (?:de[rs])?|tot intrekking van|tot wijziging van|que deroga|que modifica|que altera|que revoga|de abrogare a|de modificare a|uchylające|zmieniające|kuriuo iš dalies keičiam\w*|kuriuo panaikinam\w*|groza|atceļ|om ändring av|om upphävande av|om ophævelse af|om ændring af|che abroga|che modifica|recante modifica)'
ABBR={'nr','no','art','n°','pkt','ust','poz','lit','par','sec','reg','dir','p','pp','vol','cf','ibid','op','sz','č','zm','r','z','ed','co','inc','st','s','al','dz','u','urz','oj','jo','pbeu','eur','abs','bgbl','nos','núm','n'}
def _clause(pre):   # current clause: cut at ';', at a blank line, or at '. ' before a capitalised word that is not after an abbreviation
  seg=re.split(r';|\n\s*\n',pre[-360:])[-1]
  for m in reversed(list(re.finditer(r'\.\s+(?=[A-ZÀ-Ý][a-zà-ÿ])',seg))):
    w=(re.findall(r'[^\W\d_°]+°?$',seg[:m.start()]) or [''])[-1].lower()
    if w not in ABBR and len(w)>1:return seg[m.end():]
  return seg
def eu(x):
  pre=x['pre'];post=x['post']
  seg=_clause(pre)
  if re.search(OBJW+r'[\s,]+(?:[^\W\d_]+[\s,]+){0,6}$',pre[-90:]):return 'eu_object_of_amending_title'   # '… Decision of 16 April 2010 repealing [Decision 2006/236/EC]'
  if re.search(EUNUM+r'[^;]{0,250}?'+OBJW[4:],seg,re.I):return 'eu_in_title_of_other_act'   # '… Regulation 1308/2013 … repealing Regulations 637/2008 and [73/2009]'
  if re.search(r'(?i)(?:as (?:last )?amended by|amended by|endret ved|geändert durch|modifié(?:e)? par|gewijzigd (?:bij|door)|zmienion\w* |modificad[oa] por|módosított|ändrad genom|ændret ved)[^.;]{0,160}$',pre):return 'eu_amendment_chain'
  if re.search(r'(?i)(?:transpos|umsetzung|omzetting|transpozycj|transpoz|recepisce|attuazione della|implementing|wdrażając|įgyvendin|ieviešan)',seg) and not re.search(r'(?i)\b(?:shall|must|doit|muss|moet|deve|debe|musi|trebuie)\b',seg[-120:]+post[:80]):return 'eu_transposition_note'   # 'Transposing: Directive 98/21/EEC …', 'La transposición de la Directiva … mediante Real Decreto'
  return None
# ---------------- Wording (missing word) ----------------
ARTICLES={'the','a','an','el','la','los','las','le','les','un','une','uno','una'}
def wording(x):
  w=ins_word(x);pre=x['pre'];post=x['post']
  pw=(re.findall(r'[^\W\d_]+',pre[-40:]) or [''])[-1].lower();nw=(re.findall(r'[^\W\d_]+',post[:40]) or [''])[0].lower()
  # (tried 'article at a line break': removed a confirmed error in the random reads for 8 false alarms; not kept)
  if (x.get('k'),w) in WWORD:return 'wording_low_yield_word'                 # learned: inserted words readers (almost) never confirm, e.g. 'which', 'las'
  if w in ARTICLES and (('p',w,pw) in WLEX or ('n',w,nw) in WLEX):return 'wording_lexicon_optional'
  # (tried a zero-yes lexicon for other inserted words: lost 6 of 415 held-back confirmed errors and 1 backlog error; not kept)
  return None
FN={'dup':dup,'par':par,'num':num,'eu':eu,'other':wording,'gap':wording}
def screen(x):
  f=FN.get(x.get('k'))
  try:return f(x) if f else None
  except Exception:return None
