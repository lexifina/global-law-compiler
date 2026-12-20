import hashlib,json,pathlib,re
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
pat=re.compile(r'(?<![\w-])[a-záéíóúñü]{7,30}(?![\w-])',re.I)
lex=set(json.loads(pathlib.Path(__file__).with_name('lex.json').read_text()))
fix={}
for w in sorted(lex):
 for n in range(2,6):
  for j in range(len(w)-n+1):
   z=w[:j]+w[j:j+n]+w[j:]
   if z in fix and fix[z]!=w:fix[z]=None
   else:fix[z]=w
fix={z:w for z,w in fix.items() if w and z not in lex}
def matches(t,l):
 if l!='es':return []
 return [(m.start(),m.end(),100 if fix[m[0].lower()] in t.lower() else 85 if len(m[0])-len(fix[m[0].lower()])>=3 else 65) for m in pat.finditer(t) if m[0].lower() in fix]
