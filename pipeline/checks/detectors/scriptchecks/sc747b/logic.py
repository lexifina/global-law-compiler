import re,collections,hashlib,json,gzip,itertools
from datetime import date
rules={
 'fi':('vähintään','enintään','ei saa','saa','tarkoitetaan|määritellään|tarkoittaa'),
 'ee':('vähemalt','kuni|kõige rohkem','ei või|ei tohi','võib|peab|tohib','tähendab|mõistetakse|käesoleva .{1,32} tähenduses'),
 'no':('minst','høyst|maksimalt','skal ikke|må ikke|kan ikke','skal|kan|må','menes|forstås|defineres')}
def events(c,t):
 lo,hi,neg,pos,d=rules[c]
 for s in re.split(r'\n|(?<!\d)\.\s+(?=[A-ZÄÖÅÕÜÆØ])',t):
  s=re.sub(r'^\s*(?:\(\d+\)|\d+[.)]|[a-z]\))\s*','',s).strip(' ;.').lower()
  if not 18<=len(s)<=450:continue
  def key(m):return (s[:m.start()]+' @ '+s[m.end():]).strip()
  for m in re.finditer(fr'\b({neg}|{pos})\b',s):
   if len(key(m))>=25: yield 'pol',key(m),int(bool(re.fullmatch(neg,m[0])))
  for m in re.finditer(fr'\b({lo}|{hi}) (\d{{1,5}}) (?=[a-zåäöüõøæ])',s):
   yield 'min' if re.fullmatch(lo,m[1]) else 'max',key(m),int(m[2])
  if re.search(fr'\b(?:{d})\b',s):
   for m in re.finditer(r'(?<![§\d.,])\b\d{1,4}\b(?= (?:år|dager|meter|päivä\w*|vuot\w*|aasta\w*|päeva\w*|kg|mm|m|km|prosent\w*|protsent\w*)\b)',s):yield 'def',key(m),int(m[0])
def conflict(a,b):
 (r,k,x),(s,l,y)=a,b
 return k==l and ((r==s and r in ('pol','def') and x!=y) or (r=='min' and s=='max' and x>y) or (r=='max' and s=='min' and y>x))
no=r'forskrift (?:av )?(\d{1,2})\.? (januar|februar|mars|april|mai|juni|juli|august|september|oktober|november|desember) (\d{4}) nr\. (\d+)\b'
ee=r'(\d{1,2})\. (jaanuari|veebruari|märtsi|aprilli|mai|juuni|juuli|augusti|septembri|oktoobri|novembri|detsembri) (\d{4})(?:\. a)? määrus\w* nr (\d+)\b'
def refs(c,t):
 if c=='fi':return
 for m in re.finditer(no if c=='no' else ee,t,re.I):
  left=t[:m.start()].lower();right=t[m.end():].lower();a,b,y,n=m.groups();k='|'.join([str(int(a)),b.lower(),y,n]);r=None
  if c=='no':
   if re.search(r'\boppheves $',left) and not re.match(r'\s*§',right) and not re.search('unntatt|med unntak|delvis',right[:350]):r='end'
   elif not re.search('opphev|overgang|tidligere|ikraft|trer i kraft|gjaldt|endring',t,re.I) and (re.search(r'\b(i|etter|jf\.|henhold til|følger av|etter reglene i) $',left) or re.match(r'\s+§',right)):r='host'
  else:
   if re.match(r' [„«"].{3,220}[»“”"](?: \(rt[^)]*\))? tunnistatakse kehtetuks\.',right):r='end'
   elif not re.search('kehtetu|jõustu|muutmi|varem',t,re.I) and re.match(r' [„«"].{3,220}[»“”"] (?:§|alusel|kohaselt)',right):r='host'
  if r:yield r,k,m[0]
H=lambda b:hashlib.sha256(b).hexdigest()
def strict(role,k,w,t):
 if (role,k,w) not in refs('no',t):return False
 if role=='host':return not re.search(r'gebyr|skal lyde|lyde:|erstatter|var |tidligere|utstedt|gitt med hjemmel|utløp|før \d|frem til|fram til|inntil|gjaldt|har vært|notif[iy]kasjons|militær',t,re.I)
 z=t[:t.index(w)].lower();m=re.search(r'(?:trer i kraft |gjelder fra )(?:straks|(?:fra )?\d{1,2}\. [a-z]+ (\d{4}))(?:\.|,)\s*(?:og )?(?:samtidig|fra samme (?:tidspunkt|dato|tid)) oppheves $',z)
 return bool(m and (not m[1] or int(k.split('|')[2])<=int(m[1])<=2025) and not re.search('gebyr|bortsett|likevel|gjelder fortsatt|inntil|overgang|viderefør|med mindre|unntatt',t,re.I))
