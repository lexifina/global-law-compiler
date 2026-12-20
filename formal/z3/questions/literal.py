"""Two raw-to-field paths. Literal observations only. Context never inferred from a filename."""
from logic import require,typecheck
from catalogue import T,root
import sys,re,unicodedata as u
sys.path.insert(0,str(root.parent/'kit'))
from facts import extract
sys.path.pop(0)

small='零一二三四五六七八九'
def cn(n):
 if n<10:return small[n]
 if n<100:return (small[n//10] if n>=20 else '')+'十'+(small[n%10] if n%10 else '')
 return small[n//100]+'百'+(small[0] if 0<n%100<10 else '')+(('一' if 10<=n%100<=19 else '')+cn(n%100) if n%100 else '')
C={cn(i):i for i in range(1,501)}
def number(s):
 if s.isdecimal():return str(int(s))
 return str(C[s])
def read_number(t):
 if t and all(u.category(c)=='Nd' for c in t):
  out=0
  for c in t:out=out*10+u.decimal(c)
  return str(out)
 base=0;part=None
 for c in t:
  if c in small:part=small.index(c)
  else:
   require(c in '十百');base+=(10 if c=='十' else 100)*(1 if part is None else part);part=None
 require(base or part,'unread number');return str(base+(part or 0))

# Top level express mentions, never an unqualified bare number in reference position.
heads=r'(?:art\.?|article|artigo|artículo|articolul|articolo|чл\.?|член(?:от)?|čl\.?|článek|άρθρο|άρθρου|الفصل|हारा|มาตรา|მუხლი|հոդված|điều|section|sec\.?|অনুচ্ছেদ)'
def label(s,heading=True):
 s=s.strip();m=re.fullmatch(r'第([零一二三四五六七八九十百]+)[条條]',s)
 if m:return number(m[1])
 m=re.fullmatch(heads+r'\s*(\d+)\s*[.º°৷]?',s,re.I)
 if not m and heading:m=re.fullmatch(r'(\d+)[.৷]?',s)
 require(m,'not one top label');return number(m[1])
def scan_heading(s):
 # independently find the maximal numeral stream; do not strip internal punctuation
 s=s.strip();z=[];b=0
 for i,t in enumerate(s):
  if t in small+'百十' or u.category(t)=='Nd':
   if not z:b=i
   require(b+len(z)==i,'more than one numeral');z.append(t)
 tail=s[b+len(z):].strip();intro=s[:b].strip().rstrip('.').casefold()
 if intro=='第':require(tail in ('条','條'))
 else:
  require(tail in ('','.','º','°','৷'))
  require(not intro or intro in 'art article artículo articolul artigο artigo čl článek článek άρθρο άρθρου чл член членот հոդված მუხლი điều articolo الفصل section sec มาตรา অনুচ্ছেদ'.casefold().split(),'not a heading')
 return read_number(z)

def kit(s,l,k):
 hits=[r for r in extract(s,l) if r['kind']==k and r['start']==0 and r['end']==len(s) and r['raw']==s]
 require(len(hits)==1 and not hits[0]['flags'],'kit: no single unflagged full-span '+k)
 return hits[0]['data']

def second_ref(s,l):
 d=kit(s,l,'reference');require(d.get('level') in ('article','section','chapter') and not d.get('last'),'not one article')
 if d['level']=='chapter':require(l=='ar' and s.startswith('الفصل'))
 return read_number(d['label'])

months={}
for line in '''january february march april may june july august september october november december
janvier février mars avril mai juin juillet août septembre octobre novembre décembre
enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre
janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro
януари февруари март април май юни юли август септември октомври ноември декември
јануари февруари март април мај јуни јули август септември октомври ноември декември
ιανουαρίου φεβρουαρίου μαρτίου απριλίου μαΐου ιουνίου ιουλίου αυγούστου σεπτεμβρίου οκτωβρίου νοεμβρίου δεκεμβρίου
ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie
ledna února března dubna května června července srpna září října listopadu prosince'''.splitlines():
 for i,m in enumerate(line.split(),1):months[m]=i

def date(s):
 s=s.lower()
 if m:=re.fullmatch(r'(\d{4})-(\d\d)-(\d\d)',s):return tuple(map(int,m.groups()))
 if m:=re.fullmatch(r'(\d\d?)([.\-/])(\d\d?)\2(\d{4})',s):
  require(int(m[1])>12,'day order not explicit');return int(m[4]),int(m[3]),int(m[1])
 if m:=re.fullmatch(r'ngày (\d\d?) tháng (\d\d?) năm (\d{4})',s):return int(m[3]),int(m[2]),int(m[1])
 if m:=re.fullmatch(r'([\w]+) (\d\d?)(?:st|nd|rd|th)?,? (\d{4})',s):return int(m[3]),months[m[1]],int(m[2])
 m=re.fullmatch(r'(\d\d?)(?:st|nd|rd|th|\.)? (?:day of |de )?([^ ,]+),? (?:de )?(\d{4})',s)
 require(m,'no explicit day, month and year');return int(m[3]),months[m[2]],int(m[1])
def kitdate(s,l):
 d=kit(s,l,'date');require(not d.get('era') and d.get('calendar') in (None,'gregorian'),'calendar?')
 return tuple(int(d[k]) for k in ('year','month','day'))
words={}
for row in ['zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen',
 'zero um dois três quatro cinco seis sete oito nove dez onze doze treze catorze quinze dezesseis dezessete dezoito dezenove',
 'zero um dois três quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezasseis dezassete dezoito dezanove']:
 words.update({w:i for i,w in enumerate(row.split())})
words.update(uma=1,duas=2,cem=100)
for row in ('twenty thirty forty fifty sixty seventy eighty ninety','vinte trinta quarenta cinquenta sessenta setenta oitenta noventa'):
 for i,w in enumerate(row.split(),2):
  words[w]=i*10
  for j,a in enumerate(('one two three four five six seven eight nine' if row.startswith('t') else 'um dois três quatro cinco seis sete oito nove').split(),1):words[w+('-' if row.startswith('t') else ' e ')+a]=i*10+j

def amount(s,l):
 require(l in {'en','pt'})
 m=re.fullmatch(r'([^()]+)\s+\(([^()]+)\)',s.lower());require(m,'not a number pair')
 a,b=m.groups()
 if a[0].isdecimal():a,b=b,a
 return str(words[a]),number(b)

def band(s,l,second):
 # Specific Portuguese population table grammar. This reading takes plain de ... e de até as inclusive.
 require(l=='pt')
 if not second:
  n=r'(\d{1,3}(?:\.\d{3})+) \([^()]+\)(?: de)? habitantes'
  m=re.fullmatch(r'[a-z]\) \d+ \([^()]+\) Vereadores, nos Municípios (?:de |com )(mais de )?'+n+' e de até '+n+r';(?: e)?',s)
  require(m,'expected lower and upper population clauses')
  return int(m[2].replace('.',''))+bool(m[1]),int(m[3].replace('.',''))
 # Chunk at inhabitants, then parse qualifiers right-to-left.
 head,middle,last=s.split('habitantes');require(last.strip() in (';','; e'))
 def population(t):
  t,q=t.rsplit(' (',1);require(q.endswith((')',' )',') de')));pre,x=t.rsplit(' ',1)
  bits=x.split('.');require(0<len(bits[0])<=3 and all(len(z)==3 for z in bits[1:]))
  return pre,int(''.join(bits))
 a,x=population(head.rstrip());b,y=population(middle.rstrip());require(b.strip()=='e de até')
 cue=a.split('nos Municípios ')[1];require(cue in ('de','com mais de','de mais de'))
 return x+int('mais' in cue),y

def tokens(s,second):
 # Intentional literal lexical profile, not a morphological word segmenter.
 if not second:
  require(re.fullmatch(r'[^\W\d_]+(?: [^\W\d_]+)+',s),'expected space-separated tokens')
  return [m[0] for m in re.finditer(r'[^\W\d_]+',s)]
 a=s.split(' ');require(all(t.isalpha() for t in a),'word boundary?');return a

def fields(k,ts,l,second=False):
 require(all(s and len(s)<=4000 for s in ts))
 if k in ('labels','skipped'):
  return [list(map(scan_heading if second else label,ts))]
 if k in ('omission','doubled'):
  require(len(ts)==1+(k=='omission'));return [tokens(t,second) for t in ts]
 if k in ('locator','pinpoint','constitutional','federal'):
  require(len(ts)>=2 and (k=='pinpoint' or len(ts)==2))
  return [[second_ref(ts[0],l) if second else label(ts[0],False)],list(map(scan_heading if second else label,ts[1:]))]
 if k in ('bands','overlap','impossible'):
  parts=[band(t,l,second) for t in ts];require(len(parts)>1 and parts==sorted(parts))
  pairs=[str(v) for r in parts for v in r]
  return [[pairs[0],pairs[-1]],pairs] if k=='bands' else [pairs]
 if k=='calendar' or k=='year':
  s,=ts;y,m,d=kitdate(s,l) if second else date(s)
  return [[f'{y:04d}-{m:02d}-{d:02d}' if k=='calendar' else str(y)]]
 if k=='figures':
  s,=ts
  if second:
   d=kit(s,l,'pair');v,w=d['word_value'],d['digit_value']
  else:v,w=amount(s,l)
  require(v.isdecimal() and w.isdecimal());return [[v],[w]]
 if k=='brackets':
  s,=ts;return [[''.join(c for c in s if c in '()') if second else re.sub(r'[^()]','',s)]]
 if k=='body':
  s,=ts;return [[str(sum(not c.isspace() for c in s) if second else len(re.sub(r'\s','',s)))]]
 raise ValueError('need typed evidence')

def twice(k,ts,l):
 a,b=[fields(k,ts,l,p) for p in [False,True]];require(a==b,'different translations');typecheck(T[k]['op'],a);return a,b
