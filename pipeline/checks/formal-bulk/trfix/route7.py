"""Recognized operands only. Well-formed projections are not authenticated facts of law."""
import re,hashlib,json
from collections import defaultdict,Counter
from functools import lru_cache
from kit import engine as E
import graph
digit=re.compile(r'\d');D=r'\d{1,10}'
# bare decimal parts and dash in a digit sequence are unsafe: exclude. Range extends beyond lower unit.
arrow=r'(?:hasta|bis|through|to|au|à|al|a|do|tot|até|po|до|日至|至|から|[–—]|\s-\s)'
express=re.compile(r'(?i)(?<![\w.,/+−-])('+D+r')\s{0,5}('+arrow+r')\s{0,5}('+D+r')(?!\d|[.,/]\d|[-–—])')
heading=re.compile(r'(?i)(?:from|de|del|vom|von|от|od|dès|van|desde|entre)\s*$');end=re.compile(r'(?i)[ \t]{0,3}(?:days?|years?|months?|hours?|%|kg|mm|cm|km|litres?|jours?|ans?|mois|d[ií]as?|meses|años|anos|lat|dni|dni[a]?|tage[n]?|jahre[n]?|stunden|дней|лет|日|年|月|天)(?![a-z])')
# Reject unattached years, article ranges and phone-like or scale spans. Dates require separate treatment.
count=re.compile(r'(?<![\d.,/+−-])\d{1,10}(?!\d|[.,/]\d|[-–—])');timelex=re.compile(r'(?i)\s*(?:(?:full|clear|working|business|calendar|natural|consecutive|roboczych|kalendarzowych|corridos|úteis|hábiles|calendaires|ouvrables|连续|工作)\s*)?(?:days?|years?|months?|hours?|jours?|ans?|mois|d[ií]as?|meses|años|anos|lat|dni|dnia|tage[n]?|jahre[n]?|stunden|дней|лет|日|年|月|天)(?![a-z])')
munit=re.compile(r'(?i)[ \t]{0,4}(?:%|kg|mm|cm|km|litres?|kg|m²|m³|persons?|habitants?|hectares?|metres?|ha|m2|m3)(?![a-z])')
sym={'<=':'le','>=':'ge','<':'lt','>':'gt','≤':'le','≥':'ge'}
refword=re.compile(r'(?i)(?<!\w)(?:art(?:icle|igo|[íi]culo|ikel|icolo|ykuł)?\.?|section|sec\.?|paragraph|para\.?|пункт|статья|ust\.?|§)[ \t\xa0]*$')
fullyear=re.compile(r'(?<!\d)(?:1[789]|20)\d\d(?!\d)');mdigits=re.compile(r'(?<!\d)\d{3,6}(?!\d)')
# Compare named full dates within a provision only. Require another in the same order & punctuation style.
@lru_cache(80)
def styles(lang):
 p=E.pack(E.loadcode(lang));names=[s for s in p.month if len(s)>=4 and all(t.isalpha() for t in s)]
 if not names or lang not in ('en','fr','es','de','it','nl','pt','pl','sv','ro','cs','fi','da','no','ca','id','tr'):return None
 month='(?:'+E.alt(names)+')';day=r'(?:0?[1-9]|[12]\d|3[01])';sp=r'[ \t\u00a0]{1,4}';y=r'(?P<y>\d{3,6})(?!\w|[./-]\d)'
 return [re.compile(r'(?i)(?<![\w/-])'+z+y) for z in [day+r'\.?'+sp+month+sp,day+sp+'de'+sp+month+sp+'de'+sp,month+sp+day+','+sp]]
def years(s,c,t,F):
 if not fullyear.search(t) or not (rs:=styles(c[2])):return
 for j,reg in enumerate(rs):
  found=list(reg.finditer(t))
  if len(found)<2:continue
  good=[m for m in found if fullyear.fullmatch(m['y'])]
  if not good:continue
  s.gates['fbyear']+=1
  for m in found:
   if len(m['y'])==4 and not fullyear.fullmatch(m['y']):continue
   partner=good[0] if good[0]!=m else (good[1] if len(good)>1 else None)
   if partner is None:continue
   x=len(m['y']);F.append(['Y',*m.span(),j,*partner.span(),x]);s.q('year',c,*m.span(),[3,x,4],x!=4,'printed year width in adjacent full-date style',7,[j,*partner.span()])
# Compare only singleton labels; slash, period and comma can introduce lower levels.
locator=re.compile(r'(?i)\s*(?:§{1,2}|arts?\.?|art(?:icles?|ículos?|igos?|ikels?|icoli?|icolo|ykuł|icolul)|sections?|sec\.?|пункт|стать[яие]|член|чл\.?|уст\.?|ust\.?|par(?:agraph|a)?\.?|článek|abs\.?|comma|alinéa|lid|artikel|punkt|кап\.?|第)\s*([1-9][0-9]{0,6})(?:[º°ª]|条|條|项|項|款)?\s*')
cutoff=re.compile(r'(?i)(?:by|before|prior to|until|after|on or before|as of|not later than|no later than|au plus tard le|avant le|jusqu.au|à compter du|hasta el|antes del?|a partir del?|entro il|fino al|até|bis zum|spätestens am|vóór|tot|uiterlijk op|do dnia|z dniem|не позднее|до)\s+$')
movement=re.compile(r'(?i)\b(?P<key>increase[ds]?|increasing|raised|reduced|lowered|decreas(?:e[ds]?|ing))\s+from\s+(?P<x>\d{1,7})\s*(?P<u>%|kg|days?|years?|hours?|months?)?\s+to\s+(?P<y>\d{1,7})\s*(?P<v>%|kg|days?|years?|hours?|months?)(?![\w/])')
# Explicit introductory phrases; store no bare term text. Include numbered unquoted definitions.
term=re.compile(r'''(?im)(?:^|[;\n]|\bthe term |\ble terme |\bel término |\bo termo )[ \t]*(?:(?:\(?[0-9a-z]{1,3}[.)]|[–—-])[ \t]+)?(?:the term )?([a-zÀ-ÿ][a-zÀ-ÿ’'\-]*(?:[ \t]+[a-zÀ-ÿ][a-zÀ-ÿ’'\-]*){0,5})[ \t]+(?:means|shall mean|has the meaning|is defined as|refers to|désigne|signifie|s[’\x27]entend|significa|se entiende|designa|bedeutet|bezeichnet|oznacza|si intende|betekent)\b''')
cue=re.compile(r"(?i)\b(?:means|mean|meaning|defined|refers|désigne|signifie|entend|significa|entiende|designa|bedeutet|bezeichnet|oznacza|intende|betekent)\b")
# cache compound-free numeral forms limited to values from the kit; reject ambiguous articles/ordinals.
@lru_cache(90)
def durations(l):
 p=E.pack(l);forms={E.FOLD(k):v for k,v in p.d.get('words',{}).items() if len(k)>=3 and isinstance(v,int) and 2<=v<=365 and k.isalpha()}
 if not forms:return None
 return E.rx(E.L+'('+E.alt(forms)+r')[ \t\xa0]{1,4}(?:'+E.named(p.d,E.TIME)+')'+E.R),forms
# A duration in words before its parenthesised digit witness.
@lru_cache(90)
def witnesses(l):
 v=durations(l)
 if not v:return None
 p=E.pack(l);return E.rx(E.L+'('+E.alt(v[1])+r')[ \t\xa0]{0,4}\(\s*(\d{1,4})\s*\)[ \t\xa0]{0,4}(?:'+E.named(p.d,E.TIME)+')'+E.R),v[1]
not_first=re.compile(r'(?i)(?:[a-zÀ-ÿ][-‐‑]|hundred|thousand|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|and|or|et|y|cent|mil|e|i)\s*$')
def numeral(s,c,t,F,p):
 if not digit.search(t):return
 d=witnesses(p.code) if '(' in t else None
 if d:
  s.gates['fbwritten']+=1
  for m in d[0].finditer(t):
   before=t[max(0,m.start()-26):m.start()];last=before.split()
   if last and (not_first.search(before) or E.FOLD(last[-1]) in p.word):continue
   if E.FOLD(m[1]) not in d[1]:continue
   x,y=d[1][E.FOLD(m[1])],int(m[2]);F.append(['W',*m.span(),m.lastgroup,x,y]);s.q('written',c,*m.span(),[8,x,y],x!=y,'duration word and figure',8,[m.lastgroup])
 if c[2]=='en':
  s.gates['fbchange']+=1
  for m in movement.finditer(t):
   if m['u'] and m['u'].lower()!=m['v'].lower():continue
   up=m['key'].lower().startswith(('inc','rai'));x,y=int(m['x']),int(m['y']);a,b=(x,y) if up else (y,x)
   F.append(['M',*m.span(),up,x,y]);s.q('change',c,*m.span(),[7,a+1,b],a>=b,'announced direction',8,[up])
 s.gates['fbcorridor']+=1
 bands=[]
 for m in express.finditer(t):
  unit=end.match(t,m.end());a,b=m.span();pre=t[max(0,a-24):a];op=heading.search(pre)
  if not unit or refword.search(pre) or m[2].strip() in ('a','al') and not op or a>1 and pre[-2].isdigit() and pre[-1].isspace():continue
  if m[2].strip() in ('–','—','-') and not op:continue
  x,y=int(m[1]),int(m[3]);z=unit.end();u=E.FOLD(unit[0]);F.append(['I',a,z,x,y,u]);s.q('corridor',c,a,z,[7,x,y],x>y,'two endpoints with trailing measure',7,[b,u]);bands.append((a,z,x,y,u))
 for (a,b,x,y,u),(i,j,v,w,h) in zip(bands,bands[1:]):
  if x>y or v>w or x>=v or y>=w or h!=u or i-b>110 or t[b:i].count('\n')!=1 or not re.fullmatch(r'[ \t:;|–—\n.,]*',t[b:i]):continue
  F.append(['B',a,j,x,y,v,w]);s.gates['fbsteps']+=1;s.q('steps',c,a,j,[2,x,y,v,w],v!=y+1,'two line-separated integer cells',6,[b,i,u])
 years(s,c,t,F)
 if fullyear.search(t) and p.month and c[2] in ('en','fr','pt','es','it','de','nl','pl','ru'):
  s.gates['fbexpiry']+=1
  for rule in p.dates[:2]:
   for m in rule.finditer(t):
    if not fullyear.fullmatch(m['year']):continue
    a,b=m.span();pre=t[max(0,a-48):a];q=cutoff.search(pre)
    if not q or q.start() and pre[q.start()-1].isalpha():continue
    y,mo,da=int(m['year']),p.month[E.FOLD(m['m'])],int(m['day']);k=a-len(pre)+q.start()
    try:__import__('datetime').date(y,mo,da);bad=False
    except ValueError:bad=True
    F.append(['T',k,b,y,mo,da]);s.q('expiry',c,k,b,[5,y,mo,da],bad,'civil date on explicit time boundary',8,[a])
class Sites:
 def __init__(self,x,src):
  self.index=graph.Index(x,src);self.defs=defaultdict(dict)
 def add(self,s,c,t,path,F):
  if self.index.q:self.index.remember(c,t,path)
  if len(t)>60000:s.skip['length']+=1;return
  p=E.pack(E.loadcode(c[2]));numeral(s,c,t,F,p)
  if cue.search(t):
   s.gates['fbhead']+=1
   for m in term.finditer(t):
    a,b=m.span(1);w=E.FOLD(m[1]);tag=graph.token(w);v=int(tag,16)
    if not w[0].isalpha() or w[0].isdigit() or len(w)<2 or len(w)>70 or w.split()[-1] in ('the','any','which','that','it','this','such','he','she','by','of'):continue
    d=self.defs[c[3]];k=c[2],tag;old=d.get(k);bad=bool(old)
    if old is None:d[k]=[c[0],a,b]
    F.append(['H',a,b,tag,old]);s.q('head',c,a,b,[4,v]+([v] if bad else []),bad,'literal unquoted head repeated in projected act and language',6,old)
 def read(self,s):
  ix=self.index
  if not ix.q or not ix.ids:return
  prev=None;seen=set()
  for i,a,b,raw,act,j,path,r,grammar in graph.joined(ix.q,ix.ids):
   s.fcts['import']+=1
   if not raw or not a or a<0 or not b or not path or len(path)!=1 or not path[0] or not path[0].isascii() or not path[0].isdecimal() or len(path[0])>7 or len(raw)>44:continue
   if not (id:=ix.ids.get(i)):continue
   c,t=ix.v[id]
   if t[a:b]!=raw:s.skip['citation_span']+=1;s.faults.write(json.dumps([c[0],'citation_span',a,b])+'\n');continue
   m=locator.fullmatch(raw)
   if not m:continue
   if prev!=id:prev=id;seen.clear()
   token=(a,b,path[0])
   if token in seen:continue
   seen.add(token);s.gates['fbpin']+=1;x,y=int(m[1]),int(path[0]);s.q('pin',c,a,b,[8,x,y],x!=y,'numeric pointer versus singleton indexed locator',7,[r,grammar]);s.fcts['pointer']+=1
   s.stream.write(json.dumps([c[0],'J',a,b,x,y,r,grammar],separators=(',',':'))+'\n')
