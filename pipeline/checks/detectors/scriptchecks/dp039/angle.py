import re
rx=re.compile(r'''(?<!\w)[NS]\.?\s*(\d{1,3})\s*(?:°|º|deg(?:rees?)?\.?)\s*(\d\d?)\s*['’′](?:\s*(\d\d?)\s*["”″])?\s*[EW]\.?(?!\w)''',re.I)
def bad(m):
 a,b,c=map(int,(m[1],m[2],m[3] or '0'))
 return a>90 or b>=61 or c>=61 or (a==90 and b+c>0)
def survey(s):
 ms=list(rx.finditer(s))
 if len(ms)<3 or not re.search(r'(?i)\bthence\b',s) or not re.search(r'(?i)\b(?:meters|metres|m\.)',s):return
 for m in ms:
  if bad(m) and s.count(m[0])==1:yield m.span()
