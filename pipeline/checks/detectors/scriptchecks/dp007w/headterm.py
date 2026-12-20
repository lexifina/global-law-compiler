import re
from circular import exclude
def detect(t):
 if exclude.search(t):return
 p=re.compile(r'(?m)^\s*(\d+)\.\s+(Kepala\s+)?([A-Z][a-zA-Z ]{6,75}?)\s+yang\s+selanjutnya\s+disingkat\s+(?:dengan\s+)?([A-Z]{3,8})\s+adalah\s+(Kepala\s+)?([A-Z][a-z]+)\b')
 ms=list(p.finditer(t))
 for a,b in zip(ms,ms[1:]):
  if int(a[1])+1==int(b[1]) and not a[2] and not a[5] and b[2] and b[5] and a[3]==b[3] and a[4]==b[4] and a[6]==b[6] and a[4]==''.join(x[0] for x in a[3].split()) and b.end()-a.start()<500:
   yield t[a.start():b.end()].strip()
