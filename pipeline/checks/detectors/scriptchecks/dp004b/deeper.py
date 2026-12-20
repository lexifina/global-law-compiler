import re
term=re.compile(r'(?im)^ {0,7}(\d{1,2})\)\s*(?:„)?([a-ząćęłńóśźż][a-ząćęłńóśźż ]{3,60}?)(?:”)?\s*[-–—:]\s*(?:należy\s+przez\s+to\s+rozumieć|rozumie\s+się\s+przez\s+to|oznacza)\s+([^;]{8,300});')
cite=re.compile(r'(?i)\bustaw[ęyai]\s+z\s+dnia\s+(\d{1,2})\s+([a-ząęśź]+)\s+(\d{4})\s*r\.\s*(o\s+(?:planowaniu\s+i\s+)?zagospodarowaniu\s+przestrzennym|[–—-]?\s*prawo\s+budowlane)\b')
def norm(s):return ' '.join(s.lower().split())
def checks(t):
 seen={}
 for m in term.finditer(t):
  n,k,v=m.groups();k=norm(k);v=norm(v);d='term'
  if k in seen and int(n)>int(seen[k][0]) and seen[k][1]!=v:d='duplicate'
  yield d,m,seen.get(k,[None,None,None])[2];seen[k]=(n,v,m)
 for m in cite.finditer(t):
  day,month,year,k=m.groups();date=(int(day),month.lower(),int(year));k=norm(k)
  if k.startswith('o zagospodarowaniu'):
   if date!=(7,'lipca',1994):continue
   d='old'
  else:
   ok=(27,'marca',2003) if k.startswith('o planowaniu') else (7,'lipca',1994)
   d='correct' if date==ok else 'wrong'
  yield d,m,None
def emit(t):
 for d,m,p in checks(t):
  if d=='wrong' and norm(m[4]).startswith('o planowaniu'):yield d,m,None
  if d=='duplicate' and int(m[1])==int(p[1])+1 and ('%' in m[3])!=('%' in p[3]) and not t[p.end():m.start()].strip():yield d,m,p
