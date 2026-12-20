from circular import exclude
import re
def detect(t):
 if exclude.search(t):return
 pat=r'(?m)^\s*\d+\.\s+([A-Z][A-Za-z ]{8,90}?) yang selanjutnya disingkat ([A-Z]{2,10}) adalah ([^;\n]{8,240}?periode (\d+) \([a-z ]+\) [Tt]ahun [^;\n]*?Tahun (\d{4}) [^;\n]{1,30}?(\d{4}));'
 rows=list(re.finditer(pat,t))
 for i,a in enumerate(rows):
  for b in rows[i+1:]:
   if a[2]==b[2] and a[5]==b[5] and a[4]!=b[4] and a[6]!=b[6] and (a[1].startswith(b[1]+' Kabupaten ') or b[1].startswith(a[1]+' Kabupaten ') or a[1]==b[1]) and b.end()-a.start()<900:
    yield t[a.start():b.end()].strip()
