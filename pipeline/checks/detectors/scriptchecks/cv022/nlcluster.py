import re,hashlib,json,pathlib
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
lex=set(json.loads(pathlib.Path(__file__).with_name('lex.json').read_text()))
base='vervangende aanwijzingsbesluit oplaadpaal gezondheidsrisico hoofdstuk wetenschappelijk verplaatsen archiefbescheiden wenselijkheid toegestane elementen maatregelen afwijking exploitanten inschrijving gemeenteraad openbare veiligheid vergunning onderhavige burgemeester voorschriften uitsluitend vergunninghouder algemene artikel'.split()
fix={}
for w in base:
 for n in range(1,5):
  for i in range(len(w)-n+1):
   z=w[:i]+w[i:i+n]+w[i:]
   if z not in lex and not re.search(r'(.)\1\1',z):fix[z]=w
pat=re.compile(r'(?<![\w-])[a-z]{7,30}(?![\w-])',re.I)
def matches(t,l):
 if l!='nl':return []
 out=[]
 for m in pat.finditer(t):
  z=m[0].lower();w=fix.get(z)
  if w:out.append((m.start(),m.end(),100 if re.search(r'\b'+w+r'\b',t,re.I) else 90 if len(z)-len(w)>1 else 75))
 return out
