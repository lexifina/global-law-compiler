import json,hashlib,re,pathlib
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
pat=re.compile(r'(?<![\w-])[a-zàâéèêëîïôûùüçœ]{7,30}(?![\w-])',re.I)
lex=set(json.loads(pathlib.Path(__file__).with_name('lex.json').read_text()))
fix={}
for w in sorted(lex):
 for i in range(1,len(w)-2):
  for z in (w[:i]+w[i+1:],w[:i]+w[i+1]+w[i]+w[i+2:]):
   if z not in lex and len(z)>=7:fix[z]=w if fix.get(z,w)==w else None
def matches(t,l):
 if l not in ('fr','en+fr'):return []
 return [(m.start(),m.end(),100 if fix[m[0].lower()] in t.lower() else 80) for m in pat.finditer(t) if fix.get(m[0].lower())]
vocabulary=set('commission trifamiliale interdictions règlement autorisation bâtiment délivrance construction habitation disposition municipalité certificat'.split())
fix={z:w for z,w in fix.items() if w in vocabulary}
