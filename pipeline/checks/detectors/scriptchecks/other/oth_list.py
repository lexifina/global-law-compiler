import regex as re
# Duplicate list member, possibly with trailing conjunction repeated before the next member.
w=r'[\p{Lao}&&[\pL\pM]]'
rule=re.compile(fr'(?V1){w}{{4,}}, (?P<mark>(?P<elem>{w}{{5,24}}(?: ແລະ)?) (?P=elem))(?=, ?{w}{{4,}}| {w}{{5,}})')
def matches(t,l):
 if l!='lo':return
 for m in rule.finditer(t):
  if m['elem'].endswith(' ແລະ') or t[m.end()]==',':yield m.span('mark')
if __name__=='__main__':
 import json
 bad=['ຕິດຕາມ, ກວດກາວຽກ ກວດກາວຽກ, ລາຍງານ','ຕິດຕາມ, ກວດກາວຽກ ແລະ ກວດກາວຽກ ແລະ ລາຍງານ']
 for t in bad:
  a,b=list(matches(t,'lo'))[0];assert t[a:b].count('ກວດກາວຽກ')==2
 neg=[s for t in bad for s in [t.replace(', ',': '),t.replace('ກວດກາວຽກ','ກວດກາ',1),t.replace('ກວດກາວຽກ','ການ'),t.split(', ')[1],t.replace('ລາຍງານ','')]]
 assert not any(list(matches(s,'lo')) for s in neg)
 print(json.dumps([len(bad),len(neg)]))
