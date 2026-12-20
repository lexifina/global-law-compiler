"""Lex numbers, without deciding whether the syntax describes a band, shared scale or comparison."""
import re,json,gzip,hashlib
from strong import rule,add,validate
simple={}
for lang,words in [
('en','zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'),
('es','cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve'),
('fr','zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize'),
('de','null eins zwei drei vier fünf sechs sieben acht neun zehn elf zwölf dreizehn vierzehn fünfzehn sechzehn siebzehn achtzehn neunzehn'),
('pt','zero um dois três quatro cinco seis sete oito nove dez onze doze treze catorze quinze dezasseis dezassete dezoito dezanove'),
('it','zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove'),
('nl','nul een twee drie vier vijf zes zeven acht negen tien elf twaalf dertien veertien vijftien zestien zeventien achttien negentien')]:
 for n,w in enumerate(words.split()):simple.setdefault(w,{})[lang]=n
for lang,words in [('en','twenty thirty forty fifty sixty seventy eighty ninety'),('fr','vingt trente quarante cinquante soixante'),('es','veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa'),('pt','vinte trinta quarenta cinquenta sessenta setenta oitenta noventa'),('de','zwanzig dreißig vierzig fünfzig sechzig siebzig achtzig neunzig')]:
 for i,w in enumerate(words.split(),2):simple.setdefault(w,{})[lang]=10*i
simple['hundred']={'en':100};simple['thousand']={'en':1000}
# Do not infer decimal or thousands senses for punctuation
words=re.compile(r'(?<!\w)[^\W\d_]+(?!\w)');digit=re.compile(r'(?<!\d)(?<!\d[,.])\d+(?:[ \u202f\xa0\u2009]\d{3})*(?!\d|[.,]\d)')
def lex(d):
 t=d['text'];assert set(d)=={'key','text'} and hashlib.sha256(t.encode()).hexdigest()==d['key'];p=rule(t,reader='read27',scope='candidate numerals');offset=[0]
 for c in t:offset.append(offset[-1]+len(c.encode()))
 def mark(i,j,v,how):add(p,'number',{'n':v,'how':how},i,j,start_byte=offset[i],end_byte=offset[j])
 for m in digit.finditer(t):mark(*m.span(),int(''.join(m[0].split())),'digits')
 a=[]
 for m in words.finditer(t):
  s=simple.get(m[0].casefold(),{});u=set(s.values())
  if len(u)==1:mark(*m.span(),next(iter(u)),','.join(sorted(s)))
  if 'en'in s:a.append((*m.span(),s['en']))
 for j,(i,k,v)in enumerate(a):
  if v<=0:continue
  for x,y,w in a[j+1:j+6]:
   gap=t[k:x].lower()
   if not re.fullmatch(r'[ \-‑]+(?:and +)?',gap):break
   if w in (100,1000) and 0<v<10 and 'and'not in gap:v*=w
   elif v%100==0 and 1<=w<100:v+=w
   elif 20<=v%100 and v%10==0 and 1<=w<=9 and 'and'not in gap:v+=w
   else:break
   mark(i,y,v,'compound candidate');k=y
 validate(p);return p
if __name__=='__main__':
 r=[lex(json.loads(z))for z in gzip.open('src27.gz')];print(len(r),sum(len(x['fields'])for x in r));raw=b''.join((json.dumps(z,sort_keys=True,ensure_ascii=False)+'\n').encode()for z in r);print(hashlib.sha256(raw).hexdigest());open('read27.gz','xb').write(gzip.compress(raw,mtime=0))
