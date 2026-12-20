"""Article-level dependency leads. Require explicit number, event, rule and article link.
No inferred default dates for the whole act; not legal conclusions."""
from collections import defaultdict
import re,datetime as dt
from eu import months,month,DATE
NUM=r'[1-9][0-9]{0,3}'
ARTICLE=r'(?:(?:art(?:\.|[ií]culo|icle|ikel|icolo|igo|ykuł)?|sec(?:tion|\.)|regulation|reg\.|§)\s*(?:[Ll]\.\s*)?)'
ref=re.compile(rf'(?i)(?<!\w){ARTICLE}(?P<num>{NUM})(?![\w-])(?:\.?[º°])?(?P<other>\s+(?:of (?:the )?(?:Act|Law|Directive|Regulation|Code)|de la (?:loi|ley)|du (?:code|décret)|della (?:legge|direttiva)|des (?:Gesetzes|Vertrags)|van de (?:wet|verordening)|da (?:lei|diretiva)|ustawy z dnia))?')
labelnum=re.compile(rf'(?i)\s*(?:{ARTICLE})?({NUM})(?:\.?[º°])?[.:]?\s*')
def label(s):
 m=labelnum.fullmatch(s or '')
 return m[1] if m else None
# Role vocabulary, no numbers from a free context.
DATE2=r'(?P<d>\d{1,2})[./-](?P<m>\d{1,2})[./-](?P<y>(?:19|20)\d{2})|(?P<iso>(?:19|20)\d{2}-\d\d-\d\d)'
calendar=re.compile(rf'(?<!\d)(?:{DATE}|{DATE2})(?!\d)',re.I)
start=re.compile(r'(?i)\b(?:come[s]? into (?:force|operation)|enter[s]? into force|ha(?:s|ve) effect|take[s]? effect|shall (?:become effective|apply)|tritt in kraft|tritt\b.{0,42}?\bin kraft|in kraft tritt|entre(?:ra)? en vigueur|prend effet|est applicable|entr[ae](?:rá)? en vigor|surtirá efecto|entra in vigore|si applica|ha effetto|treedt in werking|treedt\b.{0,40}?\bin werking|wordt van kracht|wchodzi w życie|wchodzą w życie|obowiązuje|entra em vigor|produz efeitos|intră în vigoare)\b')
repeal=re.compile(r'(?i)\b(?:repealed|revoked|is hereby repealed|abrogé[es]?|aufgehoben|entfällt|außer kraft|derogad[oa]|deróga(?:se)?|abrogat[oa]|vervalt|ingetrokken|uchyla się|traci moc|revogad[oa]|revoga-se|abrogă)\b')
cleanup=re.compile(r'(?i)\b(?:spent|obsolete|redundant|without (?:a )?replacement|without substitution|ohne ersatz|ersatzlos|gegenstandslos|bereinigung|obsolète|caduc|sans remplacement|sans être remplacé|obsoleto|sin sustitu\w+|sin reemplazo|senza sostituzione|senza essere sostituito|privo di effetti|zonder vervanging|overbodig|bez zastąpienia|bez zamiennika|bez wprowadzania|zbędny|sem substituição|sem ser substituído|fără înlocuire)\b')
excepted=re.compile(r'(?i)\b(?:sav(?:e|ing|ings)|subject to|except\w*|notwithstanding|until|unless|transitional|continues?|remains?|prospective|without prejudice|preserv\w+|unbeschadet|ausgenommen|soweit|abweichend|weiter\w*|bleib\w+|übergang\w*|erst (?:ab|mit)|solange|sauf|sous réserve|jusqu|demeure|reste|maintenu|dérogation|transitoire\w*|continue|salvo|sin perjuicio|excepto|hasta|permanece|transitori\w*|seguirá|fino|fermo|resta|rimane|tenzij|behoudens|blijft|overgang\w*|totdat|uitzondering|z wyjątkiem|do czasu|zachow\w+|nadal|stosuje się dalej|przejści\w*|sem prejuízo|mantém|até|ressalv\w+|exceto|continu\w+|până)\b')
operative=re.compile(r'(?i)\b(?:shall|must|pursuant|accordance|provided (?:for|by)|defined|under|referred|requires?|gemäß|gemäss|nach|im sinne|muss|bedarf|darf|voraussetzung|ist|in verbindung|conformément|prévu\w*|visé\w*|défini\w*|doit|application|exige|conforme|deberá\w*|de acuerdo|establecid\w*|previst\w*|según|a que se refiere|definid\w*|ai sensi|di cui|deve|richiede|secondo|definit\w*|overeenkomstig|bedoeld|krachtens|volgens|vereist|moet|op grond|zgodnie|mowa|określon\w*|wymaga|musi|na podstawie|nos termos|definid\w*|referid\w*|deverá|exige|potrivit|trebuie|prevăzut\w*)\b')
edit=re.compile(r'(?i)\b(?:amend\w*|substitut\w*|insert\w*|replac\w*|remplac\w*|modifi\w*|insér\w*|geändert|eingefügt|ersetzt|folgt|sustituy\w+|modifica\w*|sostituit\w*|vervangen|wijzig\w*|zmian\w*|otrzymuje|alterad\w*)\b')
self_ref=re.compile(r'(?i)\b(?:this (?:article|section|regulation)|dieser (?:paragraph|artikel)|présent article|este art[íi](?:culo|go)|presente (?:articolo|artigo)|dit artikel|niniejszy artykuł)\b')
def day(m):
 try:
  if m['iso']:return dt.date.fromisoformat(m['iso']).isoformat()
  if m['y']:return dt.date(int(m['y']),int(m['m']),int(m['d'])).isoformat()
  return dt.date(int(m['year']),month[m['month'].lower()],int(m['day'])).isoformat()
 except (ValueError,KeyError):return None
def split(t):
 # do not split after Art., ordinal day, abbreviated number or decimal
 return re.finditer(r'.+?(?:[;\n]|(?<!\d)(?<!Art)(?<!art)(?<!Sec)(?<!Reg)\.(?=\s+[A-ZÀ-Ż]|$)|$)',t)
def facts(num,t):
 for s in split(t):
  c=s[0];a=s.start();b=s.end()
  if len(c)>620 or edit.search(cleanup.sub(" ",c)):continue
  refs=[m for m in ref.finditer(c) if not m['other']]
  if not refs and not (num and self_ref.search(c)):continue
  starts=list(start.finditer(c));rs=list(repeal.finditer(c));dates=list(calendar.finditer(c))
  if (starts or rs) and not excepted.search(c):
   if len(refs)==1:target=refs[0]['num']
   elif not refs and num and self_ref.search(c):target=num
   else:continue
   if len(starts)==len(dates)==1 and not rs and (d:=day(dates[0])):
    yield ('start',target,d,a,b)
   if len(rs)==1 and not starts and cleanup.search(c):yield ('end',target,None,a,b)
  elif not (starts or rs or dates) and num and operative.search(c) and not excepted.search(c):
   for r in refs:
    if r['num']!=num:yield ('use',r['num'],None,a+r.start(),a+r.end())
class Links:
 def __init__(self):
  self.present=defaultdict(list);self.starts=defaultdict(dict);self.ends=defaultdict(list);self.refs=[];self.stop=False
 def add(self,key,num,t,blocked=False):
  if num:self.present[num].append(key)
  if blocked or len(t)>40000:
   self.stop=True;return
  # Scope possible savings across the act. A reservation is a reason not to auto-flag.
  if excepted.search(t):self.stop=True
  for role,dest,d,a,b in facts(num,t):
   src=(key,a,b)
   if role=='start':self.starts[dest][d]=src
   elif role=='end':self.ends[dest].append(src)
   else:self.refs.append((num,dest,src))
 def edges(self):
  for n,k,src in self.refs:
   if len(self.present[n])!=1 or len(self.present[k])!=1:continue
   base=dict(source=n,target=k,use=src,dest=self.present[k][0],reservation=self.stop)
   if len(self.starts[n])==len(self.starts[k])==1:
    (d1,f1),=self.starts[n].items();(d2,f2),=self.starts[k].items()
    yield dict(base,type='nb-07',a=d1,b=d2,starts=[f1,f2],flag=(d1<d2 and not self.stop and not self.ends.get(n)))
   if self.ends.get(k):
    yield dict(base,type='nb-08',repeals=self.ends[k],flag=(not self.stop and not self.ends.get(n)))
def check(rows):
 c=Links()
 for n,t in rows:c.add(n,n,t)
 return list(c.edges())
