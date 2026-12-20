import re
# Require express full repeal on commencement; preserve redirected references.
rep=re.compile(r'Įsigaliojus šiam įstatymui, pripažinti netekusiu galios Lietuvos Respublikos ([^.;\d]{3,90}?) įstatymą Nr\. ([IVX]+-\d+) su visais pakeitimais ir papildymais\.')
ref=re.compile(r'(?<=atitinkantis )Lietuvos Respublikos ([^.;\d]{3,90}?) įstatymo \d+ straipsnio \d+ dalį')
def check(t,v,start,edition):
 if not (start and edition and start<edition):return []
 if re.search(r'iki šio|anksčiau|iki \d{4}|galiojus|pereinam',t,re.I):return []
 return [(m[0],r[0],r[2]) for m in ref.finditer(t) for r in rep.finditer(v) if r[1]==m[1]]
