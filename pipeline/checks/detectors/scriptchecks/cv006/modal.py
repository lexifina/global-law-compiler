import re
VERSION='20261219.1'
DET='oth-frmodal'
# Inflected modal + isolated past participle. Never join whitespace across lines.
M=r'(?:peut|peuvent|doit|doivent|pourra(?:ient|it|nt)?|devra(?:ient|it|nt)?|pouvai(?:t|ent)|devai(?:t|ent))'
V=r'(?:(?:commercialis|install|attribu|retourn|adress|présent|demand|effectu|autoris|désign|justifi|nomm|délivr|dépos|accord|prononc|renouvel|remplac|modifi|prolong|accept|rejet|réalis|utilis|transfér|déclar|envoy|assur|exerc|fix|appliqu|notifi|dress|sign|décid|régl|agré|délég[u])ée?s?|fait|reçu|prévu|mis|pris|été)'
pat=r'\b'+M+' '+V+r'\b'
def detect(t):
 for m in re.finditer(pat,t,re.I):
  z=m.group();v=z.split()[1];tail=t[m.end():]
  if not v.islower() or tail.startswith('-'):continue
  if v=='fait' and not re.match(r" (l['’]objet|état|appel|partie|mention)\b",tail):continue
  yield m.start(),z,100 if v=='fait' else 95 if v.endswith(('ées','és')) else 85
