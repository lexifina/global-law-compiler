import re,unicodedata,collections as C
norm=lambda t:re.sub(r'\s+',' ',''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c))).strip()
num=r'([0-9]{1,4})(?![0-9.,])'
unit=r'(integrantes|miembros|personas|representantes|consejeros|trabajadores|socios|años de edad|por ciento|votos|firmas|habitantes|participantes|alumnos|delegados)'
bounds=re.compile(r'(?:al menos|mínimo de|mínimo|no (?:podrá ser )?(?:inferior|menor) (?:a|de)|no menos de) '+num+'(?: '+unit+r')? (?:y |pero |, )?(?:a lo más|hasta|(?:un )?máximo(?: de)?|(?:ni |no )?(?:mayor|superior) (?:a|de)|(?:ni |no )?más de) '+num+' '+unit+r'\b',re.I)
def inverted(t):
 for m in bounds.finditer(' '.join(t.split())):
  if int(m[1])>int(m[3]) and (not m[2] or m[2].lower()==m[4].lower()):yield m[0]
label=r'(?:[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{2,})(?: (?:[A-ZÁÉÍÓÚÑ][a-záéíóúñ]{2,}|y|de|las?|los?|del|el|en|para)){1,14}'
acronym=re.compile(r'\b('+label+r')\s*[,;:(]\s*(?:(?:en (?:lo sucesivo|adelante)|por sus siglas)[ ,]+)?[“"]?([A-ZÑ]{3,9})\b')
def gloss(t):
 for m in acronym.finditer(t):
  v=[norm(w) for w in m[1].split() if w.istitle()];k=norm(m[2]);
  if ''.join(w[0] for w in v).endswith(k):yield k,tuple(v[-len(k):]),m[0]
external=re.compile(r'\barticulo (\d+)(?:o\.?|º)?(?:,? fraccion [ivxl]+,?)? de(?: la|l) ((?:ley|codigo) .{3,220})')
def refs(t,titles):
 s=norm(t)
 for m in re.finditer(r'\barticulo \d',s):
  e=external.match(s,m.start())
  if e:
   for title,a in titles:
    if re.match(re.escape(title)+r'(?=$|[.,;:)])',e[2]):yield a,int(e[1]);break
reverse=re.compile(r'\b([A-ZÑ]{3,10})\s*(?::|,|\.-)\s*(?:(?:a )?(?:el|la|al|las|los) )?('+label+r')')
def acr(t):
 for m in reverse.finditer(t):
  if not re.search('[^IVXL]',m[1]):continue
  words=[norm(w) for w in m[2].split() if w.istitle()]
  if len(words)>=2 and words[0][0]==m[1][0].lower():yield m[1],tuple(words)
number='(?:[0-9]{1,4}|uno|una|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|once|doce|trece|catorce|quince|dieciséis|diecisiete|dieciocho|diecinueve|veinte)'
vals='cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte'.split()
def integer(w):return int(w) if w.isdigit() else 1 if w=='una' else vals.index(w)
def intervals(t):
 for m in re.finditer(r'\b(?:de|entre|menor de|menos de|mínimo de|mínima de|inferior a|menos) ('+number+r') (?:'+unit+r' )?(?:y |ni |pero |a )(?:no )?(?:(?:mayor|más|máximo|máxima|superior) (?:de|a) )?('+number+r') '+unit+r'\b',' '.join(t.lower().split())):
  if not m[2] or m[2]==m[4]:yield integer(m[1]),integer(m[3]),m[0]
def named(t,name):
 # require exact, delimited title, reject historical context, capture enacting name in source spelling
 if re.search('abroga|vigente (?:hasta|al)|anteriormente|deroga|publicada en|expidio|expedida|dejo de|transitorio',norm(t)):return []
 return [m[0] for m in re.finditer(r'\b'+r'\s+'.join(''.join({'a':'[aá]','e':'[eé]','i':'[ií]','o':'[oó]','u':'[uú]'}.get(c,re.escape(c)) for c in w) for w in name.split())+r'(?=[,.;:)]|$)',t,re.I)]
