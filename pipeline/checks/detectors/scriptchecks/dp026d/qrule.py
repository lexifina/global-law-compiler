import re,unicodedata
fold=lambda s:''.join(x for x in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(x))
D={w:i for i,w in enumerate('cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho diecinueve veinte'.split())};D.update(un=1,una=1,cien=100)
for w,i in list(D.items()):
 if 1<=i<10:D['veinti'+w]=i+20
for i,z in enumerate('treinta cuarenta cincuenta sesenta setenta ochenta noventa'.split(),3):
 D[z]=10*i
 for w,n in list(D.items()):
  if 1<=n<10:D[z+' y '+w]=10*i+n
term='(?:'+'|'.join(sorted(D,key=len,reverse=True))+')'
rx=re.compile(r'\b(?:('+term+r')(?: por ciento)?\s*\(\s*(\d{1,3})\s*%?\s*\)|(\d{1,3})\s*%?\s*\(\s*('+term+r')(?: por ciento)?\s*\))')
exclude=re.compile(r'pena|multa|sancion|prision|inhabilit|edad|quorum|aprob|vot|nombr|representante|miembro|integrante|designa|consejer|comision|plazas|cargo|directiv|asamblea|mayoria|conformad|eleccion|presupuest|fe de erratas|debe decir')
time=re.compile(r'\b(?:dias?|mes(?:es)?|anos?|semanas?|horas?|minutos?|segundos?|plazo|duracion|periodo|calendario|habiles)\b')
def scan(s,b):
 t=fold(s)
 if len(t)!=len(s):return
 for m in rx.finditer(t):
  a=D[m[1] or m[4]];n=int(m[2] or m[3]);p=t[max(0,m.start()-85):m.start()];q=t[m.end():m.end()+80]
  if a==n or not n or not a:continue
  if exclude.search(p+q) or b!='sub' and time.search(p+q):continue
  if re.search(r'(?:\d[.,]|\by|\bmil|\bciento|cientos|\bpunto|\bcoma|\bcon)\s*$',p):continue
  yield s[m.start():m.end()],a,n
def strict(s,b,y):
 if y<2000:return
 for w,i,n in scan(s,b):
  if i<2 or n<2 or str(n).endswith(str(i)) or s.count(w)!=1:continue
  p=fold(s[:s.index(w)]).rstrip();q=fold(s[s.index(w)+len(w):])
  if re.search(r'(?:\b(?:'+term+r'|por|quinientos|setecientos|novecientos)|cientos|,)\s*$',p):continue
  if re.match(r'\s+[a-z]{4,}\b',q):yield w,i,n
