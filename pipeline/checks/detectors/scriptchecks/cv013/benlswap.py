import hashlib,re
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
pat=re.compile(r'(?<![\w-])[a-z]{7,30}(?![\w-])',re.I)
import json,pathlib
lex=set(json.loads(pathlib.Path(__file__).with_name("lex.json").read_text()))
fix={w[:i]+w[i+1]+w[i]+w[i+2:]:w for w in sorted(lex) for i in range(1,len(w)-2) if w[i]!=w[i+1]}
for w in lex:fix.pop(w,None)
def matches(t,l):
 if l!='nl':return []
 return [(m.start(),m.end(),100 if fix[m[0].lower()] in t.lower() else 80 if len(m[0])>=10 else 60) for m in pat.finditer(t) if m[0].lower() in fix and fix[m[0].lower()] in vocabulary]
vocabulary=set('artikel kruispunt huisnummer goedkeuring bijlage bibliotheek houdende ambtenaar februari sporthal basisscholen objectiviteit pleegvoogdij vormingscursussen gemeenteraad gemeentebestuur college besluit burgemeester goedgekeurd bepaald besluiten bevoegdheid openbare overeenkomst politieverordening reglement vergunning verleend aanvraag aanvragen veiligheid gemeentelijke voorschriften verantwoordelijkheid beslissing'.split())
