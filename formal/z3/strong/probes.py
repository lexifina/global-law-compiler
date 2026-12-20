"""Strong/1 conditional questions compiled on exact text nodes. Never admissions."""
import re,collections,sys,itertools
import filters_logic as L,filters_forest as R
from strong import add,ask,bind,replay,digest,require
from extract import enrich
sys.path.insert(0,'../z3-compose');sys.path.append('../compose')
import ir
I=re.I
# Integer head counts and closed min/max pairs. Neither domain nor intent inferred across different units.
unit=r'(?:persons?|members?|years?|months?|days?|months?|hours?|membres?|jours?|mois|ans?|personnes?|personas?|días?|meses|años?|anos?|dias?|pessoas|anni|mesi|giorni|membri|persone|Jahre[n]?|Tage[n]?|Monate[n]?|Mitglieder[n]?|lat|osób|dni|лет|дней|человек|años|inhabitants|habitantes|habitants|kg|km|cm|mm|ha|m|%|EUR|Euro|zł|个?月|[名人天日年歳岁元％])'
low=r'(?:not less than|not fewer than|at least|minimum of|no less than|au moins|minimum de|al menos|como mínimo|no menos de|mínimo de|pelo menos|no mínimo|não inferior a|almeno|non inferiore a|mindestens|wenigstens|co najmniej|nie mniej niż|не менее|не менше|ten minste|minstens)'
high=r'(?:not more than|not exceeding|not greater than|not over|at most|maximum of|no more than|au plus|maximum de|a lo sumo|como máximo|no más de|máximo de|no máximo|não superior a|al massimo|non superiore a|höchstens|maximal|nicht mehr als|co najwyżej|nie więcej niż|не более|не більше|ten hoogste|hoogstens)'
minmax=re.compile(r'\b'+low+r'\s+(\d{1,7})(?:\s*('+unit+r'))?[, ]{1,4}(?:(?:but|and|et|ni|mais|y|nem|e|mas|und|bis|a|i|но|и|en|doch)\s+)?'+high+r'\s+(\d{1,7})\s*('+unit+r')(?!\w)',I)
pair=re.compile(r'(?<![\d,./\-])(\d{1,6})\s*('+unit+r')\s*(以上|以下|未満|未满|以内|以內)[、，,\s]{0,3}(\d{1,6})\s*(\2)\s*(以上|以下|未満|未满|以内|以內)')
size2=re.compile(r'(?:consists? of|composed of|compris(?:e|es|ing)|(?:composé|formé)e? de|(?:compuest|integr[aá]d|constituid)[oa] (?:de|por)|compost[oa] (?:de|por|da)|besteht aus|składa się z|состоит из)\s+(\d{1,4})\s+(?:members|membres|miembros|membros|membri|Mitgliedern|członków|членов)\b',I)
quorum2=re.compile(r'\b(\d{1,4}) members (?:shall )?(?:be|form|constitute) (?:the |a )?quorum\b',I)
share=re.compile(r'(?<![\d.,/\-])([0-9]{1,3})\s*[%％]')
split=re.compile(r'\b(?:distributed|apportioned|allocated|réparti\w*|distribui\w*|reparti\w*|ripartit\w*|aufgeteilt|verteilt|podziel\w*|распредел\w*)\b[^.:;\n]{0,90}:|分配如下',I)
# Restrict to windows with two explicit complete dates.
date=r'(?:\d{4}[-./年]\d{1,2}[-./月]\d{1,2}日?|\d{1,2}[./-]\d{1,2}[./-]\d{4})'
window=re.compile(r'(?:(?:from|du|de|del|desde|dal|da|vom|von|od|с|з|van|fra|alates)\s+(?:el |le |día )?|自|从|從)('+date+r')\s*(?:起?至|から|to|through|until|au|a|al|até|bis(?: zum)?|do|по|до|tot(?: en met)?|til|kuni)\s*(?:el |le |o )?('+date+r')(?!\d)',I)
def day(s,lang):
 v=[int(x) for x in re.findall(r'\d+',s)]
 if len(re.match(r'\d+',s)[0])<4:
  if lang=='en':return
  v.reverse()
 return '%04d-%02d-%02d'%tuple(v)
def norm(s):return ' '.join(s.casefold().split())
def integers(t):return re.search('[0-9]',t)
def eligible(t):
 # Cheap shape, then only the necessary probes.
 return bool(cue.search(t) or ('%' in t and '+' in t))
cue=re.compile(r'\b(?:'+low+'|'+high+'|'+L.pen+'|'+L.below+'|'+L.above+r'|more than|shall|must|qu[oó]rum|consists? of|means|signifie|significa|except|unless|salvo si|sauf si|within|defined in|as defined|composed of|from \d|(?:du|del|de|desde|dal|da|vom|von|od|с|з|van|fra|alates)\s+(?:el |le |día )?\d|entre \d|da \d|between \d|до \d|\d{1,7} (?:to|à|a|até|до) \d)|(?:以上|以下|以内|以內|[自从從]\d)|[%％]',I)
def same(a,b):return not a or a.casefold()==b.casefold()
# Within-provision templates; result tuple contains the anchors for every parameter source.
def local(t,lang):
 if not integers(t) or L.amend.search(t):return
 def one(k,op,m,**args):return k,op,args,[m.span()]
 if '%' in t or '％' in t:
  for m in R.pp.finditer(t):yield one('A','sum',m,parts=list(map(int,re.findall('[0-9]+',m[1]))),whole=int(m[2]))
  for m in split.finditer(t):
   tail=t[m.end():].strip()
   if not tail or len(tail)>850 or re.search(r'\d[.,]\d|\b(?:up to|at least|minimum|maximum|moins|hasta|até|entre|rest|balance|remainder)\b',tail,I):continue
   v=list(share.finditer(t,m.end()));a=[int(x[1]) for x in v]
   if 2<=len(a)<=10 and max(a)<100 and min(a)>0 and len(v)==tail.count('%')+tail.count('％') and tail.count(';')+tail.count('\n')>=len(v)-1:
    yield 'A','sum',dict(parts=a,whole=100),[m.span()]+[x.span() for x in v]
 for m in L.prison.finditer(t):
  if same(m[2],m[4]):yield one('B','bounds',m,lower=int(m[1]),upper=int(m[3]))
 for m in minmax.finditer(t):
  if same(m[2],m[4]):yield one('B','bounds',m,lower=int(m[1]),upper=int(m[3]))
 for m in R.limit.finditer(t):
  a,b=int(m[2]),int(m[4]);yield one('B','bounds',m,lower=a,upper=b)
 for m in pair.finditer(t):
  if m[3]=='以上' and m[6]!='以上':yield one('B','bounds',m,lower=int(m[1]),upper=int(m[4])-int(m[6] in ('未満','未满')))
 for m in window.finditer(t):
  a,b=day(m[1],lang),day(m[2],lang)
  if a and b:yield one('C','window',m,start=a,end=b)
 for m in R.exclude.finditer(t):yield one('D','guard',m,ranges=[[int(m[1]),int(m[2])]],unless=[[int(m[4]),int(m[5])]])
 for m in L.exclude.finditer(t):yield one('D','guard',m,ranges=[[int(m[2]),None]],unless=[[int(m[4]),None]])
 for m in L.interval.finditer(t):
  if not same(m[3],m[6]):continue
  a=int(m[2])+(norm(m[1]) not in ('at least','au moins','al menos','pelo menos'));b=int(m[5])-(norm(m[4])!='at most')
  yield one('D','guard',m,ranges=[[a,None],[None,b]])
 # Compact enumerated head-count partitions; only with repeated unit and enumeration punctuation.
 if len(t)<6000:
  lows=list(L.lo.finditer(t));highs=list(L.hi.finditer(t))
  if len(highs)==1 and lows and lows[0][1] and not any(x[1] for x in lows[1:]):
   ms=lows+highs;unit0=norm(lows[0][4]);n=int(lows[0][3]);h=int(highs[0][1]);ranges=[[0,n-1]]+[[int(x[2]),int(x[3])] for x in lows[1:]]+[[h+1,None]]
   if n>0 and abs(h-int(lows[-1][3]))<=2 and all(norm(x[4])==unit0 for x in lows) and norm(highs[0][2])==unit0 and all(re.search(r'[;\n]',t[x.end():y.start()]) for x,y in zip(ms,ms[1:])):
    yield 'B','bands',dict(bands=ranges,lo=0,hi=None),[x.span() for x in ms]

# Closed matching contract: the designated term itself must occur in the uniquely identified target.
# This tests the printed lexical condition only, never infers absence of a duty.
refdef=re.compile(r'[“‘"«]([\w -]{2,58})[”’"»] (?:has the meaning (?:assigned to it|given to it|given|set out) (?:in|by)|as defined in|is defined in|au sens de l[’\']|se entiende tal como se define en el )\s*(?:section|article|artículo)\s+(\d{1,4})\b',I)
numlabel=re.compile(r'(?:(?:section|sec|art|article|artículo|artigo|§)\.?\s*)?([1-9]\d{0,4})[.º° ]*$',I)
def label(x):
 m=numlabel.fullmatch((x or '').strip());return m[1] if m else None

def compile_act(items,lang):
 """items is list (key,label,text); return k,op,params,[(key,role,i,j)...]."""
 labels=collections.defaultdict(list);sizes=[];quorums=[];edges=[];refs=[];duties=[]
 for key,l,t in items:
  if label(l):labels[label(l)].append((key,t))
  if not t or len(t)>60000 or not eligible(t):continue
  for k,op,args,ss in local(t,lang):yield k,op,args,[(key,dict(A='quantity',B='band',C='period',D='when')[k],i,j) for i,j in ss]
  if len(t)>9000 or L.amend.search(t):continue
  for p in [L.size,size2]:
   for m in p.finditer(t):sizes.append((key,L.nval(m[1]),m.span()))
  if re.search(r'qu[oó]rum',t,I):
   for p in [L.quorum,quorum2]:
    for m in p.finditer(t):quorums.append((key,L.nval(m[1]),m.span()))
  for m in L.definition.finditer(t):edges.append((key,norm(m[1]),norm(m[2]),m.span()))
  for m in refdef.finditer(t):refs.append((key,norm(m[1]),m[2],m.span()))
  if lang=='en':
   for m in L.duty.finditer(t):
    if not L.qual.search(m[0]) and not re.search(' not ',m[4],I):duties.append((key,m))
 sizes=list(dict.fromkeys(sizes));quorums=list(dict.fromkeys(quorums))
 if len(sizes)==len(quorums)==1:
  (a,n,sp),(b,h,sq)=sizes[0],quorums[0]
  if n>0:yield 'A','quorum',dict(size=n,required=h),[(a,'population',*sp),(b,'quantity',*sq)]
 if edges and len(edges)<=96:
  yield 'D','cycle',dict(edges=[[u,v] for _,u,v,_ in edges]),[(key,'definition',*sp) for key,u,v,sp in edges]
 for key,term,num,sp in refs:
  if len(labels[num])!=1:continue
  b,t=labels[num][0]
  if not t or b==key or len(t)>15000:continue
  yield 'E','meaning',dict(need=[term],provides=[term] if re.search(r'(?<!\w)'+re.escape(term)+r'(?!\w)',norm(t)) else []),[(key,'reference',*sp),(b,'scope',0,len(t))]
 if duties:
  act=ir.Program(dict(pp=[dict(prov_id=key,text=t) for key,l,t in items]));seen={}
  for key,m in duties:
   r=act.add(ir.Rule(str(len(act.rules)),act.span(key,*m.span()),norm(m[1]),norm(m[4]),'must_not' if m[3] else 'must',True))
   links=[(key,'who',*m.span(1)),(key,'what',*m.span(4)),(key,'effect',m.start(2),m.end(3) if m[3] else m.end(2))]
   yield 'join','duty',dict(group=r.group(),mode=r.mode),links
