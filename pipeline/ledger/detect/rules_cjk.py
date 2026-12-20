"""Independent surface parsers plus held EU reference resolver. No network, no verdict inputs."""
from common import *
from deps import eu_cite as eu
import datetime as dt,unicodedata,ctypes as ct,functools,csv
from functools import lru_cache
eu.REF='deps/ref'
g=ct.CDLL('./gate-cjk.so'); g.scan.argtypes=[ct.c_void_p]*3+[ct.c_int];g.scan.restype=None
g.mask.argtypes=[ct.c_char_p,ct.c_int];g.mask.restype=ct.c_uint
def mask(t):
 b=t.encode();return g.mask(b,len(b))
def masks(a):
 assert str(a.type)=='string';o=(ct.c_uint16*len(a))();_,off,buf=a.buffers();g.scan(buf.address,off.address+4*a.offset,o,len(a));return o
dates=json.load(open('deps/dates.json'));nums=json.load(open('deps/regions.json'))
num={l.replace('-','_'):{w.lower():int(n) for w,n in d.items()} for l,d in nums.items() if '_' not in l}
langs=set(num)|set(dates);refs=set(eu.forms()['languages'])
# Codes, gate bit, scope, channel, inputs, dependencies, version and ranking are explicit.
ALL='*'
registry={}
def reg(key,label,bit,lang,methods,about,cost='linear'):
 registry[key]=dict(name=label,version='1.0',bit=bit,langs=sorted(lang) if lang!=ALL else ALL,method=methods.split(),input='provision text + language',cost=cost,rule=about)
reg('dup','Repeated word',1,ALL,'script','Adjacent letters with one white space')
reg('par','Punctuation',2,ALL,'tree','Unmatched bracket on one logical line')
reg('num','Numbers and dates',4,langs,'script','Calendar, length of year and words versus parenthesised numbers')
reg('seq','List numbering',8,ALL,'tree','Same typed enumerator twice among at least three siblings')
reg('eu','Dead references',16,refs,'script','Slash citations resolved against held EU status register','multi-pattern and reference lookup')
reg('sum','Staff totals',32,{'en','fr','es','it','pt','ro'},'tree','Explicit sums and totals of neighbouring table rows')
reg('bands','Gaps in coverage',64,ALL,'tree','Consecutive integral ranges with a gap or overlap in list rows')
reg('gap','Wording',256,{'en'},'tree','Incomplete phrases and parallel obligations')
reg('xref','Wrong references',512,{'en','fr','es','it','pt'},'tree','Local cross-reference to absent numbered paragraph among contiguous peers')
@lru_cache(None)
def scope(l):return tuple(k for k,v in registry.items() if v['langs']=='*' or l in v['langs'])
@lru_cache(None)
def allowed(l):return sum(registry[k]['bit'] for k in scope(l))
# All offsets are relative to the exact supplied Unicode text. Never output surrounding names.
def h(k,a,b,reason,anchor,score,**kw):return dict(k=k,a=a,b=b,rule=reason,anchor=anchor,score=score,**kw)
letters=re.compile(r'[^\W\d_]+',re.U);rep=re.compile(r'(?<!\w)([^\W\d_]{2,35})\s\1(?!\w)',re.I)
func=set('the and of to in shall under any be is for on that by or are as it at this have been for from en un al e o para de una por los las del la el le et du les des dans un une que der die das den dem und zum zur von bei des din la pentru în sau pe şi și se na od da za es je po sa iz do vo të në dhe di il della gli da do sobre dos das'.split())
legit=set('had that can may very more time b baden entre como bei vous nous leur sein um da si state bis van des in so'.split())
def duplicate(t,l):
 for m in rep.finditer(t):
  w=m[1].lower();j=m.start();s=9 if w in func else 5
  if '\n' in m[0] or w in legit or m[1].isupper() or not t[j-50 if j>=50 else 0:j].strip():s-=3
  if s>=2:yield h('dup',j,m.end(),'same token',uid(w),s)
# Tree of nested parentheses; labels at line-start are grammar, not closing punctuation.
label=re.compile(r'(?m)^\s{0,10}(?:\([\w-]{1,6}\)|[\w-]{1,5}[.)])\s+')
paren=re.compile('[()]')
def badpar(t):
 stack=[];orphan=[]
 for m in paren.finditer(t):
  i=m.start()
  if m[0]=='(':stack.append(i)
  elif stack:stack.pop()
  else:orphan.append(i)
 return [(i,'(') for i in stack]+[(i,')') for i in orphan]
def brackets(t,l):
 # Fold equal-length width variants before balancing. Do not add a
 # second report for a provision already flagged by the ASCII rule.
 old=list(ascii_brackets(t,l))
 if old or l not in ('zh','ja','ko') or not ('（' in t or '）' in t):
  yield from old
  return
 # Amendment instructions can quote deliberately incomplete spans.
 if any(c in t for c in '「」『』“”'):return
 folded=t.translate({65288:40,65289:41})
 for hit in ascii_brackets(folded,l):
  i=hit['a']
  if t[i] not in '（）':continue
  line=t[t.rfind('\n',0,i)+1:i]
  if not line.strip() or re.search(r'(?:^|[；。、])\s*[一二三四五六七八九十0-9]{0,4}$',line):continue
  hit['anchor']=t[i]
  yield hit

def ascii_brackets(t,l):
 if t.count('(')+t.count(')')>1000:return
 err=badpar(t)
 if len(err)!=1:return
 i,w=err[0];a=t.rfind('\n',0,i)+1;b=t.find('\n',i);line=t[a:b if b>=0 else None];m=label.match(line)
 if m and a+m.end()>i or re.search(r'(?:^|[;:, ]|\b(?:point|alinéa) )\w{1,3}\)$',t[max(0,i-15):i+1]) and w==')':return
 if len(line)<16 or len(line)>2200 or '...' in line or '|' in line:return
 q=8 if re.search(r'[.;!?]\s*$',line) and not t.count('\n') and line.count('(')+line.count(')')<=5 else 3
 yield h('par',i,i+1,'unmatched',w,q)
# Bounded date grammar, calendar tests independent of engine policy.
space=r'[ \t\n,\.\-]{1,4}(?:(?:de|del|of)\s{1,2})?';wd=r'[^\W\d_]{3,20}'
dmy=re.compile(r'(?<![\w/])(\d{1,2})(?:st|nd|rd|th|er|º)?'+space+'('+wd+')'+space+r'(\d{3,5})(?!\d)',re.I)
mdy=re.compile(r'(?<!\w)('+wd+')'+space+r'(\d{1,2})(?:st|nd|rd|th)?'+space+r'(\d{3,5})(?!\d)',re.I)
before=re.compile(r'([^\W\d_]{3,20})[, .\t\n]{1,5}$')
possible=re.compile(r'\d\D{2,28}\d{3}|[A-Za-z]{3,12}\s\d{1,2},\s?\d{3}')
paren_num=re.compile(r'(?:\((\d{1,7})\)|(?<![\w.,])(\d{1,7})\s{0,2}\(([^\W\d_][\w\- ]{0,38})\))')
wordend=re.compile(r'[^\W\d_]+(?:-[^\W\d_]+)*')
@lru_cache(40000)
def val(l,w):return num.get(l,{}).get(w.lower())
# acc-dates 17 Dec 2026: what an impossible 'date' really is (accuracy/dates/src/datecls.py; tests accuracy/dates/tests).
nd_quote=re.compile(r'(?is)(?:onde\s+se\s+l[êe]|donde\s+dice|m[ií]sto\s+slov|au\s+lieu\s+de|in\s+luogo\s+d|errat[ao]\s+(?:indicazione|corrige)|em\s+vez\s+de|în\s+loc\s+de|where\s+it\s+(?:reads|says)|anstatt|statt\s+der|deve\s+ler-se)[^.;]{0,160}$')
nd_sign=re.compile(r'(?ix)(?:\b(?:n|no|nr|num|núm|nro|nos)\s?[.°º§]?\s?[°º]?|n\.\s?º|n\.\s?°|\bn\.os|\bnumero|\bnúmero|\bnumber|\bč\.|\bgaceta|\bbolet[ií]n(?:\s+judicial)?|\bencuesta|\balcance)\s*$')
def notdate(t,a,b,day):
 pre=t[max(0,a-220):a]
 if nd_quote.search(pre):return True                  # quoted inside a correction notice ('onde se lê «31 de Novembro»')
 if re.search(r"(?<!\d)\d{1,3}[,.]\Z",pre):return True             # '123,79 de décembre 1996': the decimal of an index value
 if nd_sign.search(pre.rstrip()):return True          # 'La Gaceta N° 77 de mayo 2016': an issue or act number
 if day==0 and (re.search(r'(?:^|\W)[1-3]\s$',pre) or re.search(r'[lI]$',pre) and not re.search(r'(?i)\bdel$',pre)):return True   # '1 0 de', 'l0 avril' = 10
 if re.match(r'\s*/\s*\d{2,4}',t[b:b+8]):return True  # 'de 29 de Fevereiro, 1338/2000': the year is an act number
 return False
def footyear(t,b,y):
 if len(y)!=5 or not 1800<=int(y[:4])<=2100:return False
 n=y[4:];rest=t[b:b+4000]                              # 'del 20167, boards5...': 2016 + footnote 7
 return bool(re.match(r'\s*[,.]?\s*(?:https?://|www\.|[\w-]+(?:\.[\w-]+)+/)',rest) or re.search(r'(?m)^\s*\[?'+n+r'\]?[\s.)]+\S',rest))
ymd=re.compile(r'(?<!\d)(\d{4})[ \u3000]*([年년])[ \u3000]*(\d{1,2})[ \u3000]*([月월])[ \u3000]*(\d{1,2})[ \u3000]*([日일])')
def quantities(t,l):
 if l in ('zh','ja','ko'):
  for m in ymd.finditer(t):
   if m[2]+m[4]+m[6]!=('년월일' if l=='ko' else '年月日'):continue
   y,mo,d=map(int,m.group(1,3,5))
   if not (1583<=y<=2299 and 1<=mo<=12 and 1<=d<=32):continue
   try:dt.date(y,mo,d)
   except ValueError:
    if not notdate(t,m.start(),m.end(),d):
     yield h('num',m.start(),m.end(),'invalid date',[y,mo,d,None],8)
 if l in dates and possible.search(t):
  months,days=dates[l]
  for rev,rx in enumerate((dmy,mdy)):
   for m in rx.finditer(t):
    mo=months.get(m[2-rev].lower());
    if not mo:continue
    yr,day=int(m[3]),int(m[1+rev]);a=m.start();b=m.end();rule='';score=8;want=None
    if len(m[3])!=4:
     if not 1<=day<=31 or not (m[3].startswith(('19','20','18')) and len(m[2-rev])>3) or re.match(r'[./-]\d',t[b:b+4]):continue
     rule='year length';score=4
     if footyear(t,b,m[3]):continue
    elif 1583<=yr<=2299:
     try:date=dt.date(yr,mo,day)
     except ValueError:
      if day>32:continue
      if notdate(t,a,b,day):continue
      rule='invalid date'
     else:
      w=before.search(t,max(0,a-26),a)
      if not w or (want:=days.get(w[1].lower())) is None or want==date.weekday():continue
      rule='weekday';a=w.start(1)
    if rule:yield h('num',a,b,rule,[yr,mo,day,want],score)
 if l in num and '(' in t:
  for m in paren_num.finditer(t):
   if m[2]:w=m[3].lower();i=m.start();n=val(l,w)
   else:
    left=t[max(0,m.start()-56):m.start()].rstrip();ws=wordend.findall(left)
    if not ws or not left.endswith(ws[-1]):continue
    for j in range(min(len(ws),5),0,-1):
     w=' '.join(ws[-j:]).lower();n=val(l,w)
     if n is not None and left.lower().endswith(w):break
    else:continue
    if len(ws)>j and val(l,ws[-j-1]) is not None:continue
    i=max(0,m.start()-56)+len(left)-len(w)
   d=int(m[1] or m[2]);
   if n is None or n==d or len(w)<3 or w in {'one','une','una','uma','ein','einer','uno','een','den','ten','dos','and','an','mai'} and (m[2] or n==1) or d>=1800 and d<=2200:continue
   if i and t[i-1] in '-–' or w in {'mil','hundred','thousand','million','mille'}:continue
   score=9 if d>0 and (m[1] or m[0].count(' ')) and len(w)>3 and d<1000 else 4
   yield h('num',i,m.end(),'values disagree',[n,d],score,term=w)
# Build sibling runs, ending a run at indentation or style changes or a reset.
lrx=re.compile(r'(?m)^([ \t]{0,16})(\(?)([a-z]|[A-Z]|\d{1,3})([).])\s{1,4}(?=\S)')
local=re.compile(r'(?i)\b(?:paragraph|subparagraph|paragraphe|alinéa|apartado|punto|comma|parágrafo)\s+\(?(\d{1,2})\)?\s+(?:of this (?:section|article)|du présent article|del presente (?:artículo|articolo)|deste artigo)\b')
def siblings(t):
 by=C.defaultdict(list)
 for m in lrx.finditer(t):
  if m[2] and m[4]!=')':continue
  style='n' if m[3].isdigit() else 'l' if m[3].islower() else 'u'
  v=int(m[3]) if style=='n' else ord(m[3].lower())-96
  by[m[1],m[2],m[4],style].append((v,m))
 return by
# Only like-for-like sibling labels, never infer an absent citation
# from a missing heading. seq remains governed by its existing switch.
cn_digits='一二三四五六七八九'
cn_numbers={('' if n<10 else ('' if n<20 else cn_digits[n//10-1])+'十')+
            (cn_digits[n%10-1] if n%10 else ''):n for n in range(1,100)}
extra_labels={
 'zh':r'(第)([一二三四五六七八九十\d]{1,3})([条條款项項])|([（])([一二三四五六七八九十\d]{1,3})(）)',
 'ja':r'(第)([一二三四五六七八九十\d]{1,3})([条項号])',
 'ko':r'(제)(\d{1,3})([조항호])',
 'ar':r'(المادة[ \t]+)(\d{1,3})([ :.-])',
 'ru':r'(Статья[ \t]+)(\d{1,3})([ .])',
 'uk':r'(Стаття[ \t]+)(\d{1,3})([ .])'}
def lists(t,l):
 yield from list_core(t,l,siblings(t))
 if l not in extra_labels:return
 by=C.defaultdict(list)
 for pat in extra_labels[l].split('|'):
  for m in re.finditer(r'(?m)^([ \t\u3000]{0,16})'+pat+r'(?!之|の|의|[.\d-])(?=\S|[ \t\u3000]+\S)',t):
   n=int(m[3]) if m[3].isdecimal() else cn_numbers.get(m[3])
   if n and (l in ('zh','ja','ko') and m[2]!='（' and t[m.end():m.end()+1] not in (' ','　','\t','（','(')):continue
   if n:by[m[1],m[2],m[4],m[3].isdecimal()].append((n,m))
 yield from list_core(t,l,by)

def list_core(t,l,groups):
 for key,a in groups.items():
  if len(a)<3:continue
  for j,((v,m),(w,n)) in enumerate(zip(a,a[1:])):
   if v!=w or not (j and a[j-1][0]==v-1 or j+2<len(a) and a[j+2][0]==w+1):continue
   if t[m.end():m.end()+25]==t[n.end():n.end()+25]:continue
   yield h('seq',m.start(),n.end(),'duplicate label',n[3],8 if len(a)>=4 and m[2] else 5)
  if key[-1]=='n' and l in registry['xref']['langs'] and [e[0] for e in a]==list(range(1,len(a)+1)):
   for m in local.finditer(t):
    if len(a)<int(m[1])<=len(a)+5:yield h('xref',m.start(),m.end(),'no sibling',m[1],5)
# Register match is evidence of status only; context filter demotes retrospective uses.
retired={'repealed','expired'}
historical=re.compile('repeal|abrog|remplac|modifi|histor|deroga|transito|aufgehob|ersetzt|amend|until|formerly|antérieur|avant|before|préamb|vu |considér|consid[ée]r|regard to|whereas|mention|annul',re.I)
slash=re.compile(r'\d{1,5}\s?/\s?\d{2}')
def cites(t,l):
 if not slash.search(t):return
 for x in eu.find(t,l):
  if x.get('status') not in retired:continue
  i=x['start'];j=x['end'];s=2 if historical.search(t[max(i-130,0):j+85]) else 7
  yield h('eu',i,j,x['status'],x['celex'],s,end=x.get('in_force_to'))
# Table cells. Exclude amounts with separators, incomplete tables, dates and non-integral bands.
add=re.compile(r'(?<![\w.,])((?:\d{1,5} *\+ *){1,6}\d{1,5}) *= *(\d{1,6})(?![\w.,+])')
cell=re.compile(r'(?m)^([^\n\d|]{3,80}?)(?:\t+| {2,}| *\| *)(\d{1,4})[ \t]*$')
band=re.compile(r'(?m)^[ \t|]{0,12}(\d{1,6}) *(?:-|–|to|à|a) *(\d{1,6})[ \t|]+([^\n]{1,80})$')
def totals(t,l):
 if '+' in t and '=' in t:
  for m in add.finditer(t):
   ns=list(map(int,m[1].split('+')));n=int(m[2]);
   if sum(ns)!=n:yield h('sum',m.start(),m.end(),'sum differs',[ns,n],6)
 if 'total' not in t.lower():return
 a=[];last=0
 for m in cell.finditer(t):
  if t[last:m.start()].strip():a=[]
  last=m.end();n=int(m[2]);
  if m[1].strip().lower() in ('total','totale'):
   if len(a)>=3 and sum(a)!=n and max(a)<=n:yield h('sum',m.start(),last,'column total differs',[a,n],6)
   a=[]
  else:a.append(n)
def bands(t,l):
 if t.count('\n')<3:return
 a=[];last=0
 for m in band.finditer(t):
  if t[last:m.start()].strip():a=[]
  last=m.end();u,v=int(m[1]),int(m[2]);
  if u>=v or 1700<=u<=2200:a=[];continue
  a.append((u,v,m))
  if len(a)>=4:
   ds=[a[i][0]-a[i-1][1] for i in range(len(a)-3,len(a))]
   if ds.count(1)==2 and -5<=sum(ds)-2<=6:
    j=next(i for i in range(-3,0) if ds[i+3]!=1)
    yield h('bands',a[j-1][2].start(),a[j][2].end(),'exception to unit step',[a[j-1][1],a[j][0]],5)
from deps.shared import runs
pairs=json.load(open('deps/pairs.json'));g.seed.argtypes=[ct.c_char_p,ct.c_int];g.seed.restype=None
for z in pairs:
 b=z.encode();g.seed(b,len(b))
reg('other','Wording',1024,{lang for a in pairs.values() for _,_,ds in a for cc,lang,j in ds if lang},'comparison','Two pairs of flanks match around a frequent inserted word in other law')
registry['other']['input']+=' + country'
modal=re.compile(r'\b(?:shall|must|may)\s+(?:is|are|was|were)\b',re.I)
def gaps(t,l):
 for m in modal.finditer(t):yield h('gap',m.start(),m.end(),'modal + finite verb','finite',8)
 if len(t)<95 or len(t)>7000 or t.count('shall')+t.count('must')<2:return
 k={};missing={}
 for w,a in runs(t):
  for i in range(2,len(w)-1):
   missing[tuple(w[i-2:i+2])]=a[i][0]
   if i+2<len(w) and w[i] in ('the','of','to','be','a','by','in','for','is','as','at','on','with','from','an'):
    f=tuple(w[i-2:i]+w[i+1:i+3]);
    if w[i] not in f and len(set(f))==4:k[f]=w[i]
 for f,w in k.items():
  if f in missing:
   i=missing[f];yield h('gap',i,i,'different parallel clause',w,7)
def abroad(t,l,cc):
 for w,a in runs(t):
  for i in range(2,len(w)-1):
   vs=pairs.get(' '.join(w[i-2:i+2]))
   if not vs:continue
   for word,n,ds in vs:
    for c,lang,j in ds:
     if c!=cc and l==lang and cc and c:
      yield h('other',a[i][0],a[i][0],'other text inserts',word,6 if n>=10 else 4,witness=j,foreign=c,count=n);break
checks={1:duplicate,2:brackets,4:quantities,8:lists,16:cites,32:totals,64:bands,256:gaps,1024:abroad}
def run(t,l,cc='',v=None):
 if v is None:v=mask(t)
 v &= allowed(l);out=[]
 while v:
  m=v&-v;v-=m
  if m in checks:
   gen=checks[m](t,l,cc) if m==1024 else checks[m](t,l)
   out.extend(itertools.islice(gen,4))
 return out
if __name__=='__main__':
 put('registry.json',registry)
 for text in ['Once the the law applies.','On Monday 31 April 2004, the fifteen (14) members shall vote.', '44 (thirty) items','(1) A\n(2) B\n(2) C\n(3) D','1-3 A\n4-6 D\n8-9 B\n10-11 C', 'This clause (without closure.', 'a bill published in official gazette.', 'This article shall is.', 'On Monday 10 January 2023', 'Council Regulation (EC) No 2419/2001']:
  print(mask(text),[(x['k'],x['rule']) for x in run(text,'en','us')])
